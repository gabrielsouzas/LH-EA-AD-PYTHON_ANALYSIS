import os
import glob
import zipfile
import pandas as pd
from sqlalchemy import create_engine

import matplotlib.pyplot as plt
import seaborn as sns

# ============================
# CONFIGURAÇÕES
# ============================

EXTRACT_PATH = "./banvic_data"
CATALOG_PATH = "./catalogo_banvic.xlsx"

# Configuração PostgreSQL local
# USER = "postgres"
# PASSWORD = "senha"
# HOST = "localhost"
# PORT = "5433"
# DB = "banvic"

# Configuração PostgreSQL docker
USER = "postgres"
PASSWORD = "postgres123"
HOST = "localhost"
PORT = "5432"
DB = "banvic"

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

        print(f"\n {table_name}")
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
    return catalog_df

def catalog_visualization(catalog):
    """Visualização do catálogo"""

    # Gráfico de barras - quantidade de linhas por tabela
    plt.figure(figsize=(10,6))
    sns.barplot(x="Tabela", y="Qtd Linhas", data=catalog)
    plt.xticks(rotation=45)
    plt.title("Quantidade de linhas por tabela")
    plt.show()

    # Gráfico de barras - quantidade de colunas por tabela
    plt.figure(figsize=(10,6))
    sns.barplot(x="Tabela", y="Qtd Colunas", data=catalog)
    plt.xticks(rotation=45)
    plt.title("Quantidade de colunas por tabela")
    plt.show()

def load_postgres(tables):
    """Carrega tabelas no PostgreSQL"""
    engine = create_engine(f"postgresql://{USER}:{PASSWORD}@{HOST}:{PORT}/{DB}")
    for name, df in tables.items():
        df.to_sql(name, engine, if_exists="replace", index=False)
        print(f"Tabela {name} carregada no PostgreSQL")


# Exemplo de função de visualização de dados para futuras opções de automatização, substituindo o PowerBI
def data_view(tables):

    # Exibe as primeiras linhas do DataFrame para verificar os dados
    print(tables.head())

    # Cria um gráfico de barras
    sns.barplot(x='Produto', y='Vendas', hue='Regiao', data=df)

    # Adiciona títulos e rótulos
    plt.title('Vendas de Produtos por Região')
    plt.xlabel('Produto')
    plt.ylabel('Total de Vendas')

    # Exibe o gráfico
    plt.show()

# Exemplo de função de análise exploratória simples, que mostra o volume de transacões por agência
def analytics(tables):
    # junta contas com transações
    transacoes = tables["transacoes"]
    contas = tables["contas"]
    agencias = tables["agencias"]

    df = transacoes.merge(contas, on="num_conta").merge(agencias, on="cod_agencia")

    # volume total por agência
    vol_por_agencia = df.groupby("nome")["valor_transacao"].sum().sort_values(ascending=False)

    vol_por_agencia.head(10).plot(kind="barh", title="Top 10 Agências por Volume Transacionado")
    plt.show()

# ============================
# EXECUÇÃO PRINCIPAL
# ============================

if __name__ == "__main__":
    
    # 1. Lê CSVs
    tables = load_csvs()

    # Análises exploratórias
    analytics(tables)

    # Cria catálogo
    catalog = create_catalog(tables)

    # Visualização do catálogo
    catalog_visualization(catalog)

    # Carregar no PostgreSQL
    load_postgres(tables)

    print("\n Processo finalizado com sucesso!")
