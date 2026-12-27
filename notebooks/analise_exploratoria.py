from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


arquivo = (
    Path(__file__).resolve().parents[1]
    / "datasets"
    / "raw"
    / "SampleSuperstore.csv"
)
df = pd.read_csv(arquivo)

print(df.head())

## Quais categorias e regiões geram mais receita?

faturamento_categoria = (
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print(faturamento_categoria)

## Quais produtos geram mais lucro e quais geram prejuízo?

lucro_produtos = (
    df.groupby("Sub-Category")
    .agg(
        Faturamento=("Sales", "sum"),
        Lucro=("Profit", "sum"),
        Quantidade=("Quantity", "sum")
    )
)

lucro_produtos["Margem"] = (
    lucro_produtos["Lucro"] /
    lucro_produtos["Faturamento"]
) * 100

print(lucro_produtos.sort_values(
    by="Lucro",
    ascending=False
))

## Quais estados e regiões são mais rentáveis?

analise_regional = (
    df.groupby("Region")
    .agg(
        Vendas=("Sales", "sum"),
        Lucro=("Profit", "sum"),
        Quantidade=("Quantity", "sum")
    )
)

print(analise_regional)

## Descontos elevados estão associados a uma rentabilidade menor?

analise_descontos = (
    df.groupby("Discount")
    .agg(
        Vendas=("Sales", "sum"),
        Lucro=("Profit", "sum"),
        Quantidade=("Quantity", "sum")
    )
)

print(analise_descontos)

## Qual segmento gera mais faturamento e lucro?

analise_segmentos = (
    df.groupby("Segment")
    .agg(
        Vendas=("Sales", "sum"),
        Lucro=("Profit", "sum"),
        Quantidade=("Quantity", "sum")
    )
)

print(analise_segmentos)

## Visual

faturamento_categoria.plot(
    kind="bar",
    title="Faturamento por Categoria",
    ylabel="Faturamento",
    xlabel="Categoria"
)

plt.tight_layout()
plt.show()

sns.barplot(
    data=df,
    x="Region",
    y="Profit",
    estimator=sum,
    errorbar=None
)

plt.title("Lucro por Região")
plt.tight_layout()
plt.show()