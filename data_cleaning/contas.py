import pandas as pd
import os

print("Iniciando a limpeza de dados das contas...")

# Define os caminhos dos arquivos
FILE_PATH = './banvic_data/contas.csv'
EXTRACT_PATH = './data_cleaning/clean_files/'

# Cria o diretório de extração, se ele não existir
if not os.path.exists(EXTRACT_PATH):
    os.makedirs(EXTRACT_PATH)
    print(f"Diretório '{EXTRACT_PATH}' criado com sucesso.")

# Carrega o arquivo CSV
try:
    df = pd.read_csv(FILE_PATH, sep=',')
except FileNotFoundError:
    print(f"Erro: O arquivo '{FILE_PATH}' não foi encontrado. Verifique o caminho e tente novamente.")
    exit()

# Converte as colunas de data para datetime e remove o fuso horário
df['data_abertura'] = pd.to_datetime(df['data_abertura'], format='mixed', utc=True).dt.tz_localize(None)
df['data_ultimo_lancamento'] = pd.to_datetime(df['data_ultimo_lancamento'], format='mixed', utc=True).dt.tz_localize(None)

# Separa os dados inconsistentes
# Possível inconsistência: data de abertura > data do último lançamento
df_inconsistente = df[df['data_abertura'] > df['data_ultimo_lancamento']].copy()
df_limpo = df[df['data_abertura'] <= df['data_ultimo_lancamento']].copy()

# Formata os campos de saldo
def formatar_saldo(valor):
    if pd.notna(valor):
        return f'{valor:,.2f}'.replace('.', 'temp').replace(',', '.').replace('temp', ',')
    return valor

df_limpo['saldo_total'] = df_limpo['saldo_total'].apply(formatar_saldo)
df_limpo['saldo_disponivel'] = df_limpo['saldo_disponivel'].apply(formatar_saldo)

df_inconsistente['saldo_total'] = df_inconsistente['saldo_total'].apply(formatar_saldo)
df_inconsistente['saldo_disponivel'] = df_inconsistente['saldo_disponivel'].apply(formatar_saldo)

# Salva os resultados em um arquivo Excel com duas planilhas
output_path = os.path.join(EXTRACT_PATH, 'contas_limpo.xlsx')
try:
    with pd.ExcelWriter(output_path) as writer:
        df_limpo.to_excel(writer, sheet_name='Contas Limpas', index=False)
        df_inconsistente.to_excel(writer, sheet_name='Contas Inconsistentes', index=False)
    print(f"Limpeza concluída! O arquivo '{output_path}' foi gerado com sucesso.")
except Exception as e:
    print(f"Erro ao salvar o arquivo Excel: {e}")