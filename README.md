# Análise Financeira de Vendas — Superstore

Projeto de análise de dados que investiga **faturamento, lucro e rentabilidade** de uma rede de varejo (base *Sample Superstore*), combinando uma **análise exploratória em Python** com um **dashboard interativo em Power BI**.

![Dashboard](docs/dashboard.png)

> Adicione um print do dashboard em `docs/dashboard.png` para a imagem acima aparecer.

---

## Objetivo

Responder perguntas de negócio ligadas à saúde financeira da empresa:

1. Quais categorias e regiões geram mais receita?
2. Quais produtos geram mais lucro e quais dão prejuízo?
3. Quais estados e regiões são mais rentáveis?
4. Descontos elevados estão associados a uma rentabilidade menor?
5. Qual segmento de clientes gera mais faturamento e lucro?

## Principais resultados

| Indicador | Valor |
|---|---|
| Vendas totais | US$ 2,30 milhões |
| Lucro total | US$ 286,4 mil |
| Margem de lucro | 12,5% |
| Quantidade vendida | 37.873 unidades |

- **Tecnologia** e **Material de Escritório** têm margem em torno de 17%, enquanto **Móveis** fica em apenas 2,5%, apesar de vender volume parecido.
- **Mesas (Tables)**, **Estantes (Bookcases)** e **Suprimentos (Supplies)** são as subcategorias com prejuízo. Copiadoras, Telefones e Acessórios são as mais lucrativas.
- A **Região Oeste** é a mais rentável (margem de 14,9%), e a **Central** a menos (7,9%).
- **Descontos acima de 20% geram prejuízo.** Todas as faixas de 30% a 80% terminam com lucro negativo, enquanto vendas sem desconto concentram a maior parte do lucro.

## Estrutura do repositório

```
.
├── datasets/
│   └── raw/
│       └── SampleSuperstore.csv        # base original
├── scripts/
│   └── analise_exploratoria.py         # análise exploratória em Python
├── dashboard/
│   └── Dashbord.pbix                   # dashboard em Power BI
├── docs/
│   └── dashboard.png                   # print do dashboard
├── requirements.txt
└── README.md
```

> Ajuste os caminhos conforme a organização real do seu projeto. O script lê o dataset a partir de `datasets/raw/`, uma pasta acima de onde ele está.

## Dados

Base **Sample Superstore**, com **9.994 linhas** e **13 colunas**, sem coluna de data.

| Coluna | Descrição |
|---|---|
| `Ship Mode` | Modo de envio |
| `Segment` | Segmento do cliente (Consumer, Corporate, Home Office) |
| `Country` | País |
| `City` | Cidade |
| `State` | Estado |
| `Postal Code` | CEP |
| `Region` | Região (East, West, Central, South) |
| `Category` | Categoria do produto |
| `Sub-Category` | Subcategoria do produto |
| `Sales` | Valor da venda (US$) |
| `Quantity` | Quantidade vendida |
| `Discount` | Desconto aplicado (0 a 1) |
| `Profit` | Lucro da linha (US$) |

**Observações sobre a base**

- Não há coluna de data, então não é possível analisar evolução temporal.
- Existem 17 linhas totalmente duplicadas. Como não há identificador de pedido, elas foram mantidas por poderem ser vendas distintas.

## Análise exploratória (Python)

O script `analise_exploratoria.py` calcula e imprime:

- faturamento por categoria;
- faturamento, lucro, quantidade e margem por subcategoria;
- vendas, lucro e quantidade por região, por desconto e por segmento;
- gráficos de faturamento por categoria e lucro por região.

### Como executar

```bash
# 1. Clonar o repositório
git clone <url-do-repositorio>
cd <nome-do-repositorio>

# 2. Criar o ambiente e instalar dependências
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 3. Rodar a análise
python scripts/analise_exploratoria.py
```

**requirements.txt**

```
pandas
matplotlib
seaborn
```

## Dashboard (Power BI)

Arquivo: `dashboard/Dashbord.pbix`

**Visuais**

- Cartões: Vendas, Lucro Total, Margem de Lucro e Desconto Médio
- Lucro por subcategoria (barras, com cor condicional para prejuízo)
- Margem por faixa de desconto
- Mapa de vendas por estado
- Vendas por segmento (rosca)

**Medidas DAX**

```dax
Total Vendas = SUM(Superstore[Sales])
Total Lucro  = SUM(Superstore[Profit])
Margem %     = DIVIDE([Total Lucro], [Total Vendas])
Custo Estimado = [Total Vendas] - [Total Lucro]
Desconto Médio = AVERAGE(Superstore[Discount])
```

**Coluna calculada**

```dax
Faixa Desconto =
SWITCH(
    TRUE(),
    Superstore[Discount] = 0,   "0 - Sem desconto",
    Superstore[Discount] <= 0.1, "1 - Até 10%",
    Superstore[Discount] <= 0.2, "2 - 11% a 20%",
    Superstore[Discount] <= 0.4, "3 - 21% a 40%",
    "4 - Acima de 40%"
)
```

### Como abrir

1. Abra `Dashbord.pbix` no Power BI Desktop.
2. Em **Transformar dados > Fonte**, aponte para o `SampleSuperstore.csv` no seu computador.
3. Confira os totais: vendas próximas de 2,30 milhões e lucro próximo de 286 mil.

### Atenção ao importar o CSV

Ao importar em um computador com localidade pt-BR, o ponto decimal pode ser lido como separador de milhar (`261.96` vira `26196`). Para evitar isso, converta `Sales`, `Discount` e `Profit` usando **Alterar Tipo > Usando a Localidade > Inglês (Estados Unidos)**.

## Tecnologias

- Python (pandas, matplotlib, seaborn)
- Power BI e DAX
- Power Query

## Próximos passos

- Incluir segmentações por Região, Segmento e Categoria
- Criar uma segunda página com análise por estado e cidade
- Incorporar dados de data para análise de tendência e sazonalidade

## Autor

**Lucas** — [LinkedIn](https://www.linkedin.com/) · [GitHub](https://github.com/)
