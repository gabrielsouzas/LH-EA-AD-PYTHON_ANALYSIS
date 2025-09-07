import pandas as pd
import os

print("Iniciando a limpeza dos dados de propostas de crédito...")

# Definção dos caminhos dos arquivos
FILE_PATH_PROPOSTAS = './banvic_data/propostas_credito.csv'
EXTRACT_PATH = './data_cleaning/clean_files/'

# Criação do diretório de extração, se ele não existir
if not os.path.exists(EXTRACT_PATH):
    os.makedirs(EXTRACT_PATH)
    print(f"Diretório '{EXTRACT_PATH}' criado com sucesso.")

# Carrega o arquivo CSV de propostas
try:
    df_propostas = pd.read_csv(FILE_PATH_PROPOSTAS, sep=',')
except FileNotFoundError:
    print(f"Erro: O arquivo '{FILE_PATH_PROPOSTAS}' não foi encontrado. Verifique o caminho e tente novamente.")
    exit()

# Limpa a coluna de data
df_propostas['data_entrada_proposta'] = pd.to_datetime(
    df_propostas['data_entrada_proposta'], format='mixed', utc=True
).dt.tz_localize(None)

# Formata as colunas de valores
def formatar_valor(valor):
    if pd.notna(valor):
        return f'{valor:,.2f}'.replace('.', 'temp').replace(',', '.').replace('temp', ',')
    return valor

def formatar_juros(valor):
    if pd.notna(valor):
        return str(valor).replace('.', ',')
    return valor

colunas_valores_monetarios = [
    'valor_proposta',
    'valor_financiamento',
    'valor_entrada',
    'valor_prestacao'
]

# Aplica a formatação monetária
for coluna in colunas_valores_monetarios:
    df_propostas[coluna] = df_propostas[coluna].apply(formatar_valor)

# Aplica a formatação específica para a taxa de juros
df_propostas['taxa_juros_mensal'] = df_propostas['taxa_juros_mensal'].apply(formatar_juros)

# Salva o resultado em um novo arquivo Excel
output_path = os.path.join(EXTRACT_PATH, 'propostas_credito_limpo.xlsx')
try:
    with pd.ExcelWriter(output_path) as writer:
        df_propostas.to_excel(writer, sheet_name='Propostas Limpas', index=False)
    print(f"Limpeza concluída! O arquivo '{output_path}' foi gerado com sucesso.")
except Exception as e:
    print(f"Erro ao salvar o arquivo Excel: {e}")