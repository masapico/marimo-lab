import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import random
    from datetime import date, timedelta

    import altair as alt
    import marimo as mo
    import polars as pl

    return alt, date, mo, pl, random, timedelta


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 2. データ分析と可視化

    架空の売上データを polars で集計し、altair で描画します。
    フィルタとグラフ上の選択が、そのまま Python の値として使えます。
    """)
    return


@app.cell
def _(date, pl, random, timedelta):
    _rng = random.Random(42)
    _base = {"文具": 300, "書籍": 1200, "雑貨": 800}
    sales = pl.DataFrame(
        [
            {
                "date": date(2026, 1, 1) + timedelta(days=_day),
                "region": _region,
                "category": _category,
                "amount": _rng.randint(5, 30) * _price,
            }
            for _day in range(180)
            for _region in ["東京", "大阪", "福岡"]
            for _category, _price in _base.items()
        ]
    )
    sales
    return (sales,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## フィルタ

    値を変えると、下の集計とグラフが更新されます。
    """)
    return


@app.cell
def _(mo, sales):
    region = mo.ui.dropdown(
        options=["すべて", *sales["region"].unique(maintain_order=True)],
        value="すべて",
        label="地域",
    )
    min_amount = mo.ui.slider(
        0, 30000, step=1000, value=0, label="1 件の最低金額", show_value=True
    )
    mo.hstack([region, min_amount], justify="start", gap=2)
    return min_amount, region


@app.cell
def _(min_amount, pl, region, sales):
    filtered = sales.filter(
        pl.col("amount") >= min_amount.value,
        pl.lit(region.value == "すべて") | (pl.col("region") == region.value),
    )
    filtered.group_by("category").agg(
        pl.len().alias("件数"),
        pl.col("amount").sum().alias("合計"),
        pl.col("amount").mean().round(0).alias("平均"),
    ).sort("合計", descending=True)
    return (filtered,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## グラフの選択を Python で受け取る

    グラフ上をドラッグして範囲を選ぶと、選んだ点だけが下の表に出ます。
    """)
    return


@app.cell
def _(alt, filtered, mo, pl):
    _weekly = (
        filtered.group_by(pl.col("date").dt.truncate("1w").alias("week"), "category")
        .agg(pl.col("amount").sum())
        .sort("week", "category")
    )
    chart = mo.ui.altair_chart(
        alt.Chart(_weekly)
        .mark_point(filled=True, size=60)
        .encode(
            x=alt.X("week:T", title="週"),
            y=alt.Y("amount:Q", title="売上(円)"),
            color=alt.Color("category:N", title="カテゴリ"),
            tooltip=["week:T", "category:N", "amount:Q"],
        )
        .properties(height=280),
        chart_selection="interval",
    )
    chart
    return (chart,)


@app.cell
def _(chart, mo):
    mo.ui.table(chart.value, label="選択した点")
    return


if __name__ == "__main__":
    app.run()
