import os
import glob
import pandas as pd
import numpy as np

EXTRACT_PATH = "./banvic_data"
EXPORT_PATH = "./outliers/exports" 
os.makedirs(EXPORT_PATH, exist_ok=True)


def load_csvs():
    """Lê todos os CSVs e retorna dicionário {tabela: DataFrame}"""
    tables = {}
    for file in glob.glob(os.path.join(EXTRACT_PATH, "*.csv")):
        table_name = os.path.splitext(os.path.basename(file))[0]
        df = pd.read_csv(file, sep=",", encoding="utf-8")
        tables[table_name] = df
    return tables


def detect_outliers(df, numeric_cols, method="iqr", factor=1.5):
    """Retorna dois dataframes: sem_outliers e outliers"""
    outliers_list = []
    sem_outliers = df.copy()

    for col in numeric_cols:
        if method == "iqr":
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            limite_inferior = Q1 - factor * IQR
            limite_superior = Q3 + factor * IQR
        elif method == "std":
            media = df[col].mean()
            desvio = df[col].std()
            limite_inferior = media - factor * desvio
            limite_superior = media + factor * desvio
        else:
            raise ValueError("Método deve ser 'iqr' ou 'std'.")

        mask_outliers = ~df[col].between(limite_inferior, limite_superior)
        outliers_list.append(df[mask_outliers])
        sem_outliers = sem_outliers[~mask_outliers]

        print(f"\n Coluna: {col}")
        print(f"Limites: {limite_inferior:.2f} a {limite_superior:.2f}")
        print(f"Outliers detectados: {mask_outliers.sum()}")

    df_outliers = pd.concat(outliers_list).drop_duplicates()
    return sem_outliers, df_outliers



# Carrega os dados
tables = load_csvs()

# Campos que podem conter outliers
numeric_fields = {
    "contas": ["saldo_total", "saldo_disponivel"],
    "propostas_credito": ["valor_proposta", "valor_financiamento", "valor_entrada", "valor_prestacao"],
    "transacoes": ["valor_transacao"]
}

for table, cols in numeric_fields.items():
    df = tables[table]

    # Garante que as colunas sejam numéricas
    df[cols] = df[cols].apply(pd.to_numeric, errors="coerce")

    sem_outliers, com_outliers = detect_outliers(df, cols, method="iqr", factor=3)

    # Exporta
    sem_outliers.to_csv(os.path.join(EXPORT_PATH, f"{table}_sem_outliers.csv"), index=False)
    # com_outliers.to_csv(os.path.join(EXPORT_PATH, f"{table}_outliers.csv"), index=False)

    print(f"\n Arquivos exportados para a tabela {table}:")
    print(f" {table}_sem_outliers.csv")
    print(f" {table}_outliers.csv")
