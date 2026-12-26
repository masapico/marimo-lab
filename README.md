# marimo-lab

[marimo](https://docs.marimo.io/) を試すリポジトリです。Jupyter Lab でデータ分析・可視化や結果の共有をしている人が、marimo が用途に合うかを判断するために使います。

## 始め方

[uv](https://docs.astral.sh/uv/) が必要です。

```sh
uv sync
uv run marimo edit notebooks/    # ブラウザで編集画面を開く
```

次の順に試します。

1. [01_reactivity.py](notebooks/01_reactivity.py): セルの自動再実行と、Jupyter にはない制約
2. [02_analysis.py](notebooks/02_analysis.py): polars と altair での集計・可視化、グラフ上の選択を Python で受け取る方法
3. [03_app.py](notebooks/03_app.py): ノートブックをアプリとして共有する方法

marimo 付属のチュートリアルは `uv run marimo tutorial intro` で開けます。

## Jupyter との違い

| | Jupyter | marimo |
|---|---|---|
| 実行 | 選んだセルだけ | 依存するセルも自動で実行(設定で無効化可) |
| 実行順 | 手動で実行した順 | 依存関係の順。画面上の並びは影響しない |
| 同じ変数の再定義 | できる | 複数のセルではできない(`_` で始まる名前はセル内限定) |
| 削除したセルの変数 | カーネルに残る | 消える |
| ファイル | JSON(`.ipynb`) | Python(`.py`)。Git の差分が読みやすい |
| 出力の保存 | ファイルに含まれる | `.py` には含まれない。残すには HTML などに書き出す |
| UI 部品 | ipywidgets とコールバック | `mo.ui`。値を使うセルが再実行される |
| アプリ化 | Voilà などを追加 | `marimo run` |
| `%` や `!` | 使える | 使えない |

重い処理があるノートブックでは、自動実行が負担になることがあります。その場合は自動実行を無効にするか、`mo.stop` で条件を満たすまで止めます。

## よく使うコマンド

```sh
uv run marimo run notebooks/03_app.py                          # コードを隠したアプリとして起動
uv run python notebooks/02_analysis.py                         # スクリプトとして実行
uv run marimo check notebooks/*.py                             # 変数の重複などを検査
uv run marimo export html notebooks/02_analysis.py -o out.html # 出力付きの HTML を書き出す
```

書き出した HTML は Python に接続していないので、フィルタを変えても再計算されません。操作できる形で共有するには `marimo run` を使います。

## 既存の ipynb を変換する

```sh
uv run marimo convert notebooks/jupyter/sample.ipynb -o converted.py
```

marimo 0.26.1 で [sample.ipynb](notebooks/jupyter/sample.ipynb) を変換した結果です。

| 元のコード | 変換後 | 手直し |
|---|---|---|
| `df = df.filter(...)`(別セルで再定義) | `df_1 = df.filter(...)` に改名され、後続の参照も更新 | 動作はする。分かりやすい名前に変えるとよい |
| `!echo hello` | `subprocess.call(['echo', 'hello'])` | 不要 |
| `%time ...` | コメントアウト | 必要なら `time` モジュールなどで書き直す |

保存済みの出力は変換時に失われるので、元の `.ipynb` は残しておきます。

## 参考

- [Jupyter から移る人向けのガイド](https://docs.marimo.io/guides/coming_from/jupyter/)
- [クイックスタート](https://docs.marimo.io/getting_started/quickstart/)
