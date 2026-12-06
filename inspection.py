import numpy as np
import pandas as pd

#==== 設定 ====
SEED = 42
DEFECT_RATE = {"A": 0.02, "B": 0.05, "C": 0.015}
CHECK_LINE = 5  # 要確認にする不良率（%）

def make_data():
    """11月分のダミーデータを作る"""
    rng = np.random.default_rng(SEED)
    dates = pd.date_range("2026-11-01", "2026-11-30")
    rows = []
    
    for d in dates:  # 1日ごとのループ
        for line in ["A", "B", "C"]:  #ラインを3つ設定し、各ラインのデータを設定
            production = rng.integers(450, 551)  # 生産数
            defect = rng.binomial(production, DEFECT_RATE[line])  # その日の生産数に対しての不良発生数
            good = production - defect  # 良品の数
            rows.append({"date": d, "line": line, "production": production, "defect": defect, "good": good}) # 各行のデータを配列に挿入
        
    return pd.DataFrame(rows)  # rows配列をデータフレームに変換

def add_columns(df):
    """不良率・要確認フラグを追加する"""
    # 不良率の列を追加
    df["defect_rate(%)"] = (df["defect"] / df["production"]*100).round(2)
    df["check"] = np.where(df["defect_rate(%)"] > CHECK_LINE, "要確認", "-")
    return df

def summarize(df):
    """ライン別集計とワースト5を作る"""
    # ライン別集計
    total = df.groupby("line")[["production", "defect"]].sum()
    total["defect_rate(%)"] = (total["defect"] / total["production"]*100).round(2)
    summary = total
    # Worst5
    worst5 = df.sort_values("defect_rate(%)", ascending=False).head(5)
    
    return summary, worst5

def main():
    df = make_data()
    df = add_columns(df)
    summary, worst5 = summarize(df)
    
    # 結果を表示する
    print("=== ライン別集計 ===")
    print(summary)
    print()
    print("=== 不良率ワースト5 ===")
    print(worst5)
    
    # CSVに書き出す
    df.to_csv("inspection_202611.csv", index=False, encoding="utf-8-sig")
    summary.reset_index().to_csv("summary_by_line.csv", index=False, encoding="utf-8-sig")
    worst5.to_csv("worst5.csv", index=False, encoding="utf-8-sig")
    print("csvを書き出しました")
    
if __name__ == "__main__":
    main()
    