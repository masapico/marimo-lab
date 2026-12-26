import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 1. リアクティブ実行: Jupyter との一番の違い

    marimo は、各セルが**定義する変数**と**参照する変数**から依存関係を求めます。
    セルを実行すると、その変数を使っているセルも自動で実行されます。
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 依存セルの自動実行

    `price` を `2000` に変えて実行してください。下の `total` も更新されます。
    Jupyter では、下のセルを自分で実行し直すまで古い値が残ります。
    """)


@app.cell
def _():
    price = 2000
    return (price,)


@app.cell
def _(price, quantity):
    total = price * quantity
    total


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    `quantity` は上のセルで使われていますが、定義はこの下にあります。
    実行順は画面上の並びではなく、依存関係で決まります。
    """)


@app.cell
def _():
    quantity = 4
    return (quantity,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## UI 部品も同じ仕組み

    スライダーを動かすと、`slider.value` を参照するセルが再実行されます。
    コールバックは不要です。
    """)


@app.cell
def _(mo):
    slider = mo.ui.slider(1, 20, value=5, label="n", show_value=True)
    slider
    return (slider,)


@app.cell
def _(mo, slider):
    mo.md(f"1 から {slider.value} までの合計は **{sum(range(1, slider.value + 1))}** です。")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 同じ変数を複数のセルで定義できない

    新しいセルを追加して `price = 500` と書くと、エラーになります。
    どちらの値を使うべきか決まらないためです。Jupyter から移るときに最初に戸惑いやすい点です。

    対処は主に次の 3 つです。

    - 処理を 1 つのセルにまとめる
    - 別の名前を付ける
    - `_` で始まる名前にする(そのセルの中だけで有効)

    次の 2 つのセルは、どちらも `_tmp` を使っていますが衝突しません。
    """)


@app.cell
def _():
    _tmp = [1, 2, 3]
    sum_a = sum(_tmp)
    sum_a


@app.cell
def _():
    _tmp = [10, 20, 30]
    sum_b = sum(_tmp)
    sum_b


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 削除したセルの変数は残らない

    `quantity = 3` のセルを削除すると、変数もメモリから消え、`total` のセルはエラーになります。
    Jupyter では、削除したセルの変数がカーネルに残り、再起動して初めて壊れていたと気づくことがあります。

    ## 注意: 中身の変更は追跡されない

    追跡されるのは変数の定義と参照だけです。別のセルで `items.append(4)` としても、
    `items` を使うセルは再実行されません。変更は定義と同じセルで行うか、新しい変数を作ります。
    """)


@app.cell
def _():
    items = [1, 2, 3]
    return (items,)


@app.cell
def _(items):
    extended_items = [*items, 4]
    extended_items


if __name__ == "__main__":
    app.run()
