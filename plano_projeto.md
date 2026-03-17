# Plano do Projeto

## 1.1 Objetivo do Projeto

O objetivo deste projeto é desenvolver um processo de ETL (Extract, Transform, Load) para organizar dados de transações financeiras provenientes de faturas de cartão de crédito, estruturando-os em um modelo de Data Warehouse.

A proposta visa permitir a análise dos gastos por diferentes perspectivas, como cliente, categoria de consumo, estabelecimento e tempo, facilitando a geração de insights e apoio à tomada de decisão.

---

## 1.2 Fonte de Dados

Os dados utilizados são provenientes de arquivos CSV contendo informações de transações de cartões de crédito.

Cada registro possui atributos como:

- Data da compra  
- Nome do cliente (nome no cartão)  
- Final do cartão  
- Categoria da transação  
- Descrição do estabelecimento  
- Valor da transação em reais e dólares  
- Cotação da moeda  
- Informações de parcelamento  

Os arquivos são armazenados em uma pasta local (data/) e seguem um padrão de nomenclatura.

---

## 1.3 Tecnologias Utilizadas

- Python  
- Pandas  
- CSV  
- Git/GitHub  

---

## 1.4 Etapas do Processo ETL

### Extração (Extract)

Os dados são extraídos de múltiplos arquivos CSV localizados na pasta de entrada, consolidando diferentes períodos em uma única base.

---

### Transformação (Transform)

Durante esta etapa, os dados passam por:

- Conversão de datas  
- Padronização de valores numéricos  
- Tratamento de valores nulos  
- Padronização de categorias  
- Separação de parcelas  
- Conversão de valores monetários  

---

### Carga (Load)

Os dados são carregados em um modelo dimensional (Star Schema), composto por:

- Tabela fato de transações  
- Dimensões de data, cliente, categoria e estabelecimento  

---

## 1.5 Modelagem dos Dados

O modelo adotado é o modelo estrela.

Componentes:

- Tabela Fato: transações financeiras  
- Dimensões:
  - Tempo (data)
  - Cliente
  - Categoria
  - Estabelecimento  

Esse modelo permite análises eficientes e consultas agregadas.

---

## 1.6 Resultados Esperados

- Análise de gastos por categoria  
- Análise por cliente  
- Evolução temporal dos gastos  
- Consolidação de dados históricos  
- Base para ferramentas de BI  

---

## 1.7 Estrutura do Projeto

bi-datawarehouse-transacoes/

- data/
- etl.py
- dim_cliente.csv
- dim_categoria.csv
- dim_estabelecimento.csv
- dim_data.csv
- fato_transacoes.csv
- README.md