import pandas as pd
import os

print("Iniciando a limpeza dos dados de transacoes...")

# Define os caminhos dos arquivos
FILE_PATH_TRANS = './banvic_data/transacoes.csv'
EXTRACT_PATH = './data_cleaning/clean_files/'

# Cria o diretório de extração, se ele não existir
if not os.path.exists(EXTRACT_PATH):
    os.makedirs(EXTRACT_PATH)
    print(f"Diretório '{EXTRACT_PATH}' criado com sucesso.")

# Carrega o arquivo CSV de transações
try:
    df_transacoes = pd.read_csv(FILE_PATH_TRANS, sep=',')
except FileNotFoundError:
    print(f"Erro: O arquivo '{FILE_PATH_TRANS}' não foi encontrado. Verifique o caminho e tente novamente.")
    exit()

# Limpa a coluna 'data_transacao'
df_transacoes['data_transacao'] = pd.to_datetime(
    df_transacoes['data_transacao'], format='mixed', utc=True
).dt.tz_localize(None)

# Formata a coluna 'valor_transacao'
def formatar_valor(valor):
    if pd.notna(valor):
        return f'{valor:,.2f}'.replace('.', 'temp').replace(',', '.').replace('temp', ',')
    return valor

df_transacoes['valor_transacao'] = df_transacoes['valor_transacao'].apply(formatar_valor)

# Salva o resultado em um novo arquivo Excel
output_path = os.path.join(EXTRACT_PATH, 'transacoes_limpo.xlsx')
try:
    df_transacoes.to_excel(output_path, sheet_name='Transacoes Limpas', index=False)
    print(f"Limpeza concluída! O arquivo '{output_path}' foi gerado com sucesso.")
except Exception as e:
    print(f"Erro ao salvar o arquivo Excel: {e}")