import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="売上ダッシュボード")


@app.cell
def _():
    import random

    import altair as alt
    import marimo as mo
    import polars as pl

    return alt, mo, pl, random


@app.cell
def _(pl, random):
    _rng = random.Random(42)
    sales = pl.DataFrame(
        [
            {
                "month": f"2026-{_month:02d}",
                "region": _region,
                "category": _category,
                "amount": _rng.randint(50, 200) * 1000,
            }
            for _month in range(1, 13)
            for _region in ["東京", "大阪", "福岡"]
            for _category in ["文具", "書籍", "雑貨"]
        ]
    )
    return (sales,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 売上ダッシュボード

    架空のデータです。`marimo run` で開くと、コードを隠したアプリとして表示されます。
    """)
    return


@app.cell
def _(mo, sales):
    _regions = sales["region"].unique(maintain_order=True).to_list()
    regions = mo.ui.multiselect(options=_regions, value=_regions, label="地域")
    regions
    return (regions,)


@app.cell
def _(mo, pl, regions, sales):
    mo.stop(not regions.value, mo.callout("地域を 1 つ以上選んでください。", kind="warn"))
    selected = sales.filter(pl.col("region").is_in(regions.value))
    return (selected,)


@app.cell
def _(mo, pl, selected):
    _monthly = selected.group_by("month").agg(pl.col("amount").sum()).sort("month")
    _best = _monthly.sort("amount", descending=True).row(0, named=True)
    mo.hstack(
        [
            mo.stat(f"{selected['amount'].sum():,} 円", label="年間売上", bordered=True),
            mo.stat(f"{_monthly['amount'].mean():,.0f} 円", label="月平均", bordered=True),
            mo.stat(_best["month"], label="最高の月", caption=f"{_best['amount']:,} 円", bordered=True),
        ],
        widths="equal",
    )
    return


@app.cell
def _(alt, mo, pl, selected):
    _data = selected.group_by("month", "category").agg(pl.col("amount").sum())
    _chart = (
        alt.Chart(_data)
        .mark_bar()
        .encode(
            x=alt.X("month:O", title="月"),
            y=alt.Y("amount:Q", title="売上(円)"),
            color=alt.Color("category:N", title="カテゴリ"),
            tooltip=["month:O", "category:N", "amount:Q"],
        )
        .properties(height=300, width="container")
    )
    mo.ui.tabs({"グラフ": _chart, "表": mo.ui.table(selected)})
    return


if __name__ == "__main__":
    app.run()
