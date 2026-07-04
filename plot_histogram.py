"""
製造データ可視化テンプレ — ヒストグラム＋基本統計を1コマンドで出力する
HandaLab 無料配布テンプレ / https://handa-lab.booth.pm
"""

import sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # GUI不要（サーバー・CI環境でも動く）
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from pathlib import Path

# Windows で日本語を表示するフォント設定（Mac は 'Hiragino Sans'、Linux は 'Noto Sans CJK JP'）
matplotlib.rcParams["font.family"] = ["Meiryo", "Yu Gothic", "MS Gothic",
                                       "Hiragino Sans", "Noto Sans CJK JP",
                                       "DejaVu Sans"]

# ── 設定（ここだけ書き換えてください） ────────────────────────────
CSV_PATH   = "sample_data.csv"   # 計測データのCSVファイルパス
COLUMN     = "寸法_mm"            # 分析する列名
USL        = 10.30               # 規格上限（不要なら None）
LSL        = 9.70                # 規格下限（不要なら None）
TARGET     = 10.00               # 目標値（不要なら None）
BINS       = 20                  # ヒストグラムのビン数
OUTPUT_DIR = "output"            # 出力先フォルダ
# ─────────────────────────────────────────────────────────────────


def load_data(path: str, column: str) -> pd.Series:
    """CSVを読み込んで指定列を返す"""
    df = pd.read_csv(path)
    if column not in df.columns:
        raise ValueError(f"列 '{column}' が見つかりません。存在する列: {list(df.columns)}")
    return df[column].dropna()


def print_stats(series: pd.Series) -> None:
    """基本統計をコンソールに出力"""
    print(f"\n{'='*40}")
    print(f"  列名    : {series.name}")
    print(f"  件数    : {len(series)}")
    print(f"  平均    : {series.mean():.4f}")
    print(f"  標準偏差: {series.std(ddof=1):.4f}")
    print(f"  中央値  : {series.median():.4f}")
    print(f"  最小値  : {series.min():.4f}")
    print(f"  最大値  : {series.max():.4f}")
    print(f"{'='*40}\n")


def plot(series: pd.Series, output_dir: str) -> Path:
    """ヒストグラムを描画してPNGで保存"""
    out = Path(output_dir)
    out.mkdir(exist_ok=True)
    save_path = out / f"histogram_{series.name}.png"

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(series, bins=BINS, color="#3B82F6", edgecolor="white", linewidth=0.5)

    # 規格線・目標線
    if USL is not None:
        ax.axvline(USL, color="#EF4444", linestyle="--", linewidth=1.5, label=f"USL = {USL}")
    if LSL is not None:
        ax.axvline(LSL, color="#EF4444", linestyle="--", linewidth=1.5, label=f"LSL = {LSL}")
    if TARGET is not None:
        ax.axvline(TARGET, color="#10B981", linestyle="-", linewidth=1.5, label=f"Target = {TARGET}")

    ax.set_title(f"ヒストグラム — {series.name}", fontsize=14, pad=12)
    ax.set_xlabel(series.name, fontsize=11)
    ax.set_ylabel("頻度", fontsize=11)
    ax.yaxis.set_major_locator(ticker.MaxNLocator(integer=True))
    ax.legend(fontsize=10)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    plt.close()
    return save_path


def main():
    data = load_data(CSV_PATH, COLUMN)
    print_stats(data)
    saved = plot(data, OUTPUT_DIR)
    print(f"[OK] ヒストグラムを保存しました: {saved}")


if __name__ == "__main__":
    main()
