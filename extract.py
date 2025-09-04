import os
import glob
import zipfile
import pandas as pd
from sqlalchemy import create_engine

# ============================
# CONFIGURAÇÕES
# ============================

EXTRACT_PATH = "./banvic_data"
CATALOG_PATH = "./catalogo_banvic.xlsx"

# Configuração PostgreSQL local
USER = "postgres"
PASSWORD = "123456"
HOST = "localhost"
PORT = "5433"
DB = "banvic"

# Configuração PostgreSQL docker
# USER = "postgres"
# PASSWORD = "postgres123"
# HOST = "localhost"
# PORT = "5432"
# DB = "banvic"

# ============================
# FUNÇÕES
# ============================


def load_csvs():
    """Lê todos os CSVs e retorna dicionário {tabela: DataFrame}"""
    tables = {}
    for file in glob.glob(os.path.join(EXTRACT_PATH, "*.csv")):
        table_name = os.path.splitext(os.path.basename(file))[0]
        df = pd.read_csv(file, sep=",", encoding="utf-8")
        tables[table_name] = df

        print(f"\n📂 {table_name}")
        print("Colunas:", list(df.columns))
        print("Linhas:", len(df))
    return tables


def create_catalog(tables):
    """Gera catálogo em Excel com resumo das tabelas"""
    catalog = []
    for name, df in tables.items():
        catalog.append({
            "Tabela": name,
            "Qtd Linhas": len(df),
            "Qtd Colunas": len(df.columns),
            "Colunas": ", ".join(df.columns)
        })
    catalog_df = pd.DataFrame(catalog)
    catalog_df.to_excel(CATALOG_PATH, index=False)
    print(f"Catálogo salvo em {CATALOG_PATH}")


def load_postgres(tables):
    """Carrega tabelas no PostgreSQL"""
    engine = create_engine(f"postgresql://{USER}:{PASSWORD}@{HOST}:{PORT}/{DB}")
    for name, df in tables.items():
        df.to_sql(name, engine, if_exists="replace", index=False)
        print(f"Tabela {name} carregada no PostgreSQL")


# ============================
# EXECUÇÃO PRINCIPAL
# ============================

if __name__ == "__main__":
    
    # 1. Ler CSVs
    tables = load_csvs()

    # 2. Criar catálogo
    create_catalog(tables)

    # 3. Carregar no PostgreSQL
    load_postgres(tables)

    print("\n Processo finalizado com sucesso!")
