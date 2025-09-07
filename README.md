# LH-EA-AD-PYTHON_ANALYSIS

Data Analysis/Analytics Engineering Challenge - Lighthouse

Esse projeto em python foi desenvolvido para automatizar tarefas de limpeza e analise prévia dos dados para uso futuro em outras ferramentas de análise.

Também é demonstrada uma atuomaitzação simples de análise, para futuramente ser implementada, uma vez entendido mais o padrão de dados do negócio.

## Passo a passo para utilizar e entender o projeto

### 1. Criar ambiente virtual

```shell
  py -m venv .
```

Isso cria um ambiente virtual para a instalação de bibliotecas apenas dentro de um ambiente de desenvolvimento seguro, sem buscar instalações de libs em outros lugares do SO, isolando a aplicação.

### 2. Ativar o ambiente virtual no Shell do windows para instalar as libs no ambiente isolado

```shell
  .\Scripts\Activate.ps1
```

### 3. Instalar as depêndencias do projeto

```shell
  pip install -r requirements.txt
```

### 4. Banco de dados

Para extrair os dados para um banco relacional, utilizei o docker.

Com ele foi possível criar uma instãncia do PostgreSQL já com o banco banvic criado e também uma outra instância do pgAdmin, para a visualização dos dados.

O arquivo com as configurações é o `docker-compose.yml`.

### 5. Limpeza dos dados

Dados brutos em arquivos separados por virgula podem vir com formatações complicadas para lidar, por isso a limpeza de dados vai ajustar datas, valores reais, entre outros campos.

Para efetuar a limpeza de dados, foram colocados os arquivos brutos do desafio na pasta banvic_data e criada a pasta data_cleaning, com o código para a limpeza:

- `contas.py`;
- `propostas_creditos.py`;
- `transacoes.py`.

Execute cada programa para efetuar a limpeza dos seus respectivos arquivos.

Exemplo:

```shell
  py contas.py
```

Um arquivo limpo será gerado em clean_files.

### 6. Extração e visualização dos dados

No arquivo `extract_load.py` foi criado um código simples para demonstrar a extração dos dados dos arquivos brutos.

Contando também com uma visualização simples da tabela de transações, apenas como estudo de caso, pois os dados foram analisados na ferramenta PowerBI.
