# LH-EA-AD-PYTHON_ANALYSIS

Data Analysis/Analytics Engineering Challenge - Lighthouse

Esse projeto em python é para criar uma abordagem de analise dos dados do Banvic, para demontrar as oportunidades de extração possíveis e futuramente automatizar esse tipo de extração.

## Passos

1. Criar ambiente virtual

```shell
  py -m venv .
```

Isso cria um ambiente virtual para a instalação de bibliotecas apenas dentro de um ambiente de desenvolvimento seguro, sem buscar instalações de libs em outros lugares do SO, isolando a aplicação.

2. Ativar o ambiente virtual no Shell do windows para instalar as libs no ambiente isolado

```shell
  .\Scripts\Activate.ps1
```

3. Instalar as depêndencias do projeto

```shell
  pip install pandas sqlalchemy psycopg2 openpyxl
```

4. Banco de dados

Para extrair os dados para um banco relacional, utilizei o docker.

Com ele foi possível criar uma instãncia do PostgreSQL já com o banco banvic criado e também uma outra instância do pgAdmin, para a visualização dos dados.

O arquivo com as configurações é o `docker-compose.yml`.

5. Extração e carregamento dos dados
