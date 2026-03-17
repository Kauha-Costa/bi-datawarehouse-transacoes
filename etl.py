import pandas as pd
import glob

print("Iniciando ETL...")

# =========================
# 1. EXTRACT
# =========================
arquivos = glob.glob("data/Fatura_*.csv")

if len(arquivos) == 0:
    print("Nenhum arquivo encontrado na pasta data/")
    exit()

lista = []

for arquivo in arquivos:
    print(f"Lendo: {arquivo}")
    df = pd.read_csv(arquivo, sep=";", encoding="utf-8")
    lista.append(df)

dados = pd.concat(lista)

# =========================
# 2. TRANSFORM
# =========================

# Data
dados["Data de Compra"] = pd.to_datetime(
    dados["Data de Compra"],
    format="%d/%m/%Y"
)

# Categoria
dados["Categoria"] = dados["Categoria"].fillna("Nao categorizado")
dados["Categoria"] = dados["Categoria"].replace("-", "Nao categorizado")

# Valor BRL
dados["Valor (em R$)"] = (
    dados["Valor (em R$)"]
    .astype(str)
    .str.replace(",", ".")
    .astype(float)
)

# Valor USD
dados["Valor (em US$)"] = (
    dados["Valor (em US$)"]
    .astype(str)
    .str.replace(",", ".")
    .astype(float)
)

# Cotação
dados["Cotação (em R$)"] = (
    dados["Cotação (em R$)"]
    .astype(str)
    .str.replace(",", ".")
    .astype(float)
)

# Parcelas
def tratar_parcela(valor):
    if valor == "Única":
        return 1, 1
    if "/" in str(valor):
        a, b = valor.split("/")
        return int(a), int(b)
    return None, None

dados[["num_parcela", "total_parcelas"]] = dados["Parcela"].apply(
    lambda x: pd.Series(tratar_parcela(x))
)

# Manter texto da parcela
dados["parcela_texto"] = dados["Parcela"]

# =========================
# 3. DIMENSÕES
# =========================

print("Criando dimensões...")

# DIM_CLIENTE
dim_cliente = dados[['Nome no Cartão', 'Final do Cartão']].drop_duplicates()
dim_cliente['id_titular'] = range(1, len(dim_cliente) + 1)

# DIM_CATEGORIA
dim_categoria = dados[['Categoria']].drop_duplicates()
dim_categoria['id_categoria'] = range(1, len(dim_categoria) + 1)

# DIM_ESTABELECIMENTO
dim_estabelecimento = dados[['Descrição']].drop_duplicates()
dim_estabelecimento['id_estabelecimento'] = range(1, len(dim_estabelecimento) + 1)

# DIM_DATA
dim_data = pd.DataFrame()
dim_data['data'] = dados['Data de Compra'].drop_duplicates()
dim_data['id_data'] = range(1, len(dim_data) + 1)

dim_data['dia'] = dim_data['data'].dt.day
dim_data['mes'] = dim_data['data'].dt.month
dim_data['ano'] = dim_data['data'].dt.year
dim_data['trimestre'] = dim_data['mes'].apply(lambda x: (x-1)//3 + 1)
dim_data['dia_semana'] = dim_data['data'].dt.day_name()

# =========================
# 4. FATO
# =========================

print("Criando tabela fato...")

dados = dados.merge(dim_cliente, on=['Nome no Cartão', 'Final do Cartão'])
dados = dados.merge(dim_categoria, on='Categoria')
dados = dados.merge(dim_estabelecimento, on='Descrição')
dados = dados.merge(dim_data, left_on='Data de Compra', right_on='data')

fato = dados[[
    'id_data',
    'id_titular',
    'id_categoria',
    'id_estabelecimento',
    'Valor (em R$)',
    'Valor (em US$)',
    'Cotação (em R$)',
    'parcela_texto',
    'num_parcela',
    'total_parcelas'
]]

fato.columns = [
    'id_data',
    'id_titular',
    'id_categoria',
    'id_estabelecimento',
    'valor_brl',
    'valor_usd',
    'cotacao',
    'parcela_texto',
    'num_parcela',
    'total_parcelas'
]

# =========================
# 5. LOAD
# =========================

print("Salvando Data Warehouse...")

dim_cliente.to_csv('dim_cliente.csv', index=False)
dim_categoria.to_csv('dim_categoria.csv', index=False)
dim_estabelecimento.to_csv('dim_estabelecimento.csv', index=False)
dim_data.to_csv('dim_data.csv', index=False)
fato.to_csv('fato_transacoes.csv', index=False)

print("ETL finalizado com sucesso!")