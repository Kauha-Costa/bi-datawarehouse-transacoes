# Arquitetura do Data Warehouse

O modelo adotado é o Star Schema (modelo estrela), composto por uma tabela fato central e tabelas dimensão.

## Tabela Fato

FATO_TRANSACAO

Campos:

- id_data
- id_titular
- id_categoria
- id_estabelecimento
- valor_brl
- valor_usd
- cotacao
- parcela_texto
- num_parcela
- total_parcelas

## Dimensões

DIM_DATA

- id_data
- data
- dia
- mes
- trimestre
- ano
- dia_semana

DIM_TITULAR

- id_titular
- nome_titular
- final_cartao

DIM_CATEGORIA

- id_categoria
- nome_categoria

DIM_ESTABELECIMENTO

- id_estabelecimento
- nome_estabelecimento

## Descrição

O modelo estrela organiza os dados de forma a facilitar análises multidimensionais.

A tabela fato armazena as transações financeiras, enquanto as dimensões fornecem contexto analítico, permitindo consultas como:

- Gastos por categoria
- Gastos por cliente
- Evolução temporal das despesas
- Análise por estabelecimento

Essa estrutura otimiza consultas analíticas e é amplamente utilizada em projetos de Business Intelligence.