# 製造データ可視化テンプレ（無料配布）

CSV の計測データから **ヒストグラム＋基本統計** を1コマンドで出力する Python スクリプトです。

HandaLab 無料配布 / 詳細記事 → [Zenn](https://zenn.dev/handa_lab)  
GitHub → [handa-lab/free-templates](https://github.com/handa-lab/free-templates)

---

## 何ができるか

- CSV / Excel の計測値列を読み込んでヒストグラムを PNG 出力
- 平均・標準偏差・中央値・Min/Max をコンソール表示
- 規格上限（USL）・規格下限（LSL）・目標値（Target）の基準線を描画
- pandas + matplotlib だけで動く（追加インストール最小限）

---

## 使い方（3ステップ）

```
# 1. 依存インストール
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Mac / Linux
pip install -r requirements.txt

# 2. plot_histogram.py の先頭「設定」ブロックを書き換える
CSV_PATH = "あなたのデータ.csv"
COLUMN   = "計測列名"
USL, LSL = 上限値, 下限値      # 不要なら None

# 3. 実行
python plot_histogram.py
```

出力は `output/histogram_<列名>.png` に保存されます。

---

## 日本語フォントが表示されない場合

```
pip install japanize-matplotlib
```

インストール後、`plot_histogram.py` 冒頭に `import japanize_matplotlib` を1行追加してください。

---

## もっと高度な分析がしたい場合

本テンプレは「データを見る」ための最小ツールです。  
**Cp・Cpk の自動計算＋品質レポート（Excel/HTML）生成**まで必要な方は:

→ [工程能力評価テンプレ（A1）- HandaLab BOOTH](https://handa-lab.booth.pm)

---

## ライセンス

MIT License — 商用・業務利用可、改変自由、コピペ歓迎。
