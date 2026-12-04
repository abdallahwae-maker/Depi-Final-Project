"""
Egypt Energy Pulse - simple forecasting + anomaly detection
Usage:  python ereny_forecast.py merged_monthly_for_model.csv [output_folder]

What it does
1. Backtest: train on 2023-2025, test on Jan-Jun 2026, compare with a seasonal-naive baseline.
2. Forecast: next 6 months (Jul-Dec 2026) for every governorate.
3. Anomalies: months whose model error is more than 3 standard deviations for that governorate.
Outputs (CSV files can be loaded straight into Power BI):
   forecast_monthly.csv, anomalies.csv, metrics.txt, forecast_chart.png
"""
import sys, os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

src = sys.argv[1] if len(sys.argv) > 1 else "merged_monthly_for_model.csv"
out = sys.argv[2] if len(sys.argv) > 2 else "."
os.makedirs(out, exist_ok=True)

df = pd.read_csv(src, parse_dates=["date"]).sort_values(["governorate_id", "date"])
df["t"] = (df["year"] - 2022) * 12 + df["month"]          # time trend
GOVS = sorted(df["governorate_name"].unique())


def design(frame):
    """Features known in advance: last year's value, month (sin/cos), population, trend, governorate."""
    X = frame[["lag_12m", "month_sin", "month_cos", "population", "t"]].copy()
    for g in GOVS:
        X[g] = (frame["governorate_name"] == g).astype(float)
    return X

    def mape(a, b):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    mask = (a != 0) & np.isfinite(a) & np.isfinite(b)
    return float((np.abs(a[mask] - b[mask]) / a[mask]).mean() * 100) if np.any(mask) else float("nan")

# ---------- 1. Backtest ----------
train = df[(df.year >= 2023) & (df.year <= 2025)]          # lag_12m exists from 2023
test = df[(df["year"] == 2026) & (df["month"] <= 6)]
model = LinearRegression().fit(design(train), train["consumption_mwh"])
test = test.assign(pred=model.predict(design(test)))
test = test.assign(naive=test["lag_12m"])

nat = test.groupby("date")[["consumption_mwh", "pred", "naive"]].sum()
m_nat_model = mape(nat.consumption_mwh, nat.pred)
m_nat_naive = mape(nat.consumption_mwh, nat.naive)
m_row_model = mape(test.consumption_mwh, test.pred)
m_row_naive = mape(test.consumption_mwh, test.naive)

# ---------- 2. Forecast Jul-Dec 2026 ----------
final = LinearRegression().fit(design(df[df.year >= 2023]), df[df.year >= 2023]["consumption_mwh"])
rows = []
last_pop = df.sort_values(["governorate_name", "date"]).groupby("governorate_name")["population"].last()
for g in GOVS:
    for d in pd.date_range("2026-07-01", "2026-12-01", freq="MS"):
g_df = df[df["governorate_name"] == g].sort_values("date")
        g_id = int(g_df["governorate_id"].iloc[-1])
        prev_rows = g_df[g_df["date"] == d - pd.DateOffset(years=1)]
        if not prev_rows.empty:
            lag_val = float(prev_rows["consumption_mwh"].iloc[0])
        else:
            same_month = g_df[g_df["month"] == d.month]["consumption_mwh"].dropna()
            lag_val = float(same_month.iloc[-1]) if not same_month.empty else float(g_df["consumption_mwh"].dropna().iloc[-1])
        rows.append({
            "governorate_id": g_id, "governorate_name": g, "date": d,
            "year": d.year, "month": d.month, "lag_12m": lag_val,
            "month_sin": np.sin(2 * np.pi * d.month / 12), "month_cos": np.cos(2 * np.pi * d.month / 12),
            "population": last_pop[g], "t": (d.year - 2022) * 12 + d.month
        })
fut = pd.DataFrame(rows)
fut["forecast_mwh"] = final.predict(design(fut))

# ---------- 3. Anomalies (error z-score per governorate) ----------
hist = df[df.year >= 2023].copy()
hist["fitted"] = final.predict(design(hist))
hist["error"] = hist["consumption_mwh"] - hist["fitted"]
grp = hist.groupby("governorate_name")["error"]
std_err = grp.transform("std").replace(0, np.nan)
hist["z"] = (hist["error"] - grp.transform("mean")) / std_err
anom_cols = ["governorate_name", "date", "consumption_mwh", "fitted", "z"] + (["consumption_imputed"] if "consumption_imputed" in hist.columns else [])
anom = hist[hist["z"].abs() > 3][anom_cols]
anom = anom.rename(columns={"consumption_mwh": "actual_mwh", "fitted": "expected_mwh"}).round(2)

# ---------- save ----------
fc = pd.concat([
    test[["governorate_id", "governorate_name", "date", "consumption_mwh", "pred"]]
        .rename(columns={"consumption_mwh": "actual_mwh", "pred": "forecast_mwh"}).assign(type="Backtest"),
    fut[["governorate_id", "governorate_name", "date", "forecast_mwh"]].assign(type="Forecast"),
]).round(2)
fc.to_csv(f"{out}/forecast_monthly.csv", index=False)
anom.to_csv(f"{out}/anomalies.csv", index=False)

h2 = fut.groupby("date")["forecast_mwh"].sum()
txt = f"""Backtest Jan-Jun 2026 (trained on 2023-2025)
National MAPE   - model: {m_nat_model:.2f}%   seasonal-naive: {m_nat_naive:.2f}%
Governorate MAPE- model: {m_row_model:.2f}%   seasonal-naive: {m_row_naive:.2f}%
Forecast Jul-Dec 2026 national total: {h2.sum()/1e6:.2f}M MWh
Anomalies (|z| > 3): {len(anom)} of {len(hist)} governorate-months
"""
open(f"{out}/metrics.txt", "w").write(txt)
print(txt)

# ---------- chart ----------
GREEN, BLUE, GOLD = "#047954", "#336EA8", "#B8960F"
act = df.groupby("date")["consumption_mwh"].sum() / 1e6
fig, ax = plt.subplots(figsize=(8, 4), dpi=200)
ax.plot(act.index, act.values, color=GREEN, lw=2, label="Actual")
ax.plot(nat.index, nat.pred / 1e6, color=BLUE, lw=2, ls="--", marker="o", ms=4, label="Backtest (Jan-Jun 2026)")
ax.plot(h2.index, h2.values / 1e6, color=GOLD, lw=2, ls="--", marker="o", ms=4, label="Forecast (Jul-Dec 2026)")
ax.axvspan(h2.index[0] - pd.Timedelta(days=15), h2.index[-1] + pd.Timedelta(days=15), color=GOLD, alpha=0.08)
ax.set_ylabel("National consumption (M MWh)")
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", alpha=0.25)
ax.legend(frameon=False, loc="upper left")
fig.tight_layout()
fig.savefig(f"{out}/forecast_chart.png")
