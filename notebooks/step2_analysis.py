import pandas as pd
import numpy as np
import os

print("=" * 55)
print("NIFTY SECTOR ANALYSIS V2 — 2020 to 2026")
print("=" * 55)
print()

# -----------------------------------------------
# LOAD DATA
# -----------------------------------------------

script_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(script_dir, "..", "data",
                         "nifty_sector_data.csv")

df = pd.read_csv(data_path, index_col=0, parse_dates=True)

print(f"Loaded {len(df)} trading days")
print(f"Period: {df.index[0].date()} to {df.index[-1].date()}")
print()

# -----------------------------------------------
# DAILY RETURNS
# pct_change() = (today - yesterday) / yesterday
# Tells us daily percentage move of each index
# -----------------------------------------------

daily_returns = df.pct_change().dropna()

# -----------------------------------------------
# TOTAL RETURN
# How much did each index grow over full period?
# Formula: multiply all (1 + daily_return) together
# then subtract 1 to get total percentage gain
# -----------------------------------------------

total_return = (1 + daily_returns).prod() - 1

print("TOTAL RETURN (Jan 2020 to Jan 2026):")
print("-" * 40)
for idx, ret in total_return.sort_values(
        ascending=False).items():
    print(f"  {idx:<20} {ret*100:>8.1f}%")
print()

# -----------------------------------------------
# ANNUALIZED RETURN
# Converts 6-year total return to yearly rate
# Formula: (1 + total_return)^(1/6) - 1
# Allows fair comparison across time periods
# -----------------------------------------------

annualized_return = (1 + total_return) ** (1/6) - 1

print("ANNUALIZED RETURN:")
print("-" * 40)
for idx, ret in annualized_return.sort_values(
        ascending=False).items():
    print(f"  {idx:<20} {ret*100:>8.1f}% per year")
print()

# -----------------------------------------------
# VOLATILITY
# Standard deviation of daily returns * sqrt(252)
# 252 = trading days in a year
# Higher volatility = more unpredictable = more risk
# -----------------------------------------------

volatility = daily_returns.std() * (252 ** 0.5)

print("ANNUALIZED VOLATILITY (Risk):")
print("-" * 40)
for idx, vol in volatility.sort_values().items():
    print(f"  {idx:<20} {vol*100:>8.1f}%")
print()

# -----------------------------------------------
# SHARPE RATIO
# (Annualized Return - Risk Free Rate) / Volatility
# Risk free rate = 6% (RBI repo rate average)
# Higher = better return per unit of risk
# Above 1.0 = excellent
# Below 0 = worse than fixed deposit
# -----------------------------------------------

risk_free_rate = 0.06
sharpe = (annualized_return - risk_free_rate) / volatility

print("SHARPE RATIO (higher = better):")
print("-" * 40)
for idx, s in sharpe.sort_values(ascending=False).items():
    print(f"  {idx:<20} {s:>8.2f}")
print()

# -----------------------------------------------
# MAXIMUM DRAWDOWN
# The largest peak-to-trough decline in the period
# Answers: what is the worst loss an investor
# would have experienced if they bought at the
# peak and sold at the worst subsequent point?
# This is a more intuitive risk measure than
# volatility for most people
# -----------------------------------------------

def max_drawdown(returns):
    # Calculate cumulative returns
    cumulative = (1 + returns).cumprod()
    # Rolling maximum — highest point reached so far
    rolling_max = cumulative.cummax()
    # Drawdown = how far below the peak are we?
    drawdown = (cumulative - rolling_max) / rolling_max
    # Maximum drawdown = worst single drop
    return drawdown.min()

max_dd = daily_returns.apply(max_drawdown)

print("MAXIMUM DRAWDOWN (worst peak-to-trough loss):")
print("-" * 40)
for idx, dd in max_dd.sort_values().items():
    print(f"  {idx:<20} {dd*100:>8.1f}%")
print()

# -----------------------------------------------
# ROLLING 1-YEAR RETURNS
# Instead of fixing start date at Jan 2020
# we calculate return for EVERY possible
# 1-year window in the dataset
# This shows what an investor would have earned
# regardless of when they invested
# -----------------------------------------------

# 252 trading days = 1 year
rolling_1yr = daily_returns.rolling(252).apply(
    lambda x: (1 + x).prod() - 1
)

print("ROLLING 1-YEAR RETURN STATISTICS:")
print("(All possible 1-year windows in 2020-2026)")
print("-" * 55)
print(f"{'Index':<20} {'Avg':>8} {'Best':>8} "
      f"{'Worst':>8} {'%Positive':>10}")
print("-" * 55)

rolling_stats = {}
for col in rolling_1yr.columns:
    data = rolling_1yr[col].dropna()
    avg = data.mean()
    best = data.max()
    worst = data.min()
    pct_positive = (data > 0).mean() * 100
    rolling_stats[col] = {
        "avg": avg,
        "best": best,
        "worst": worst,
        "pct_positive": pct_positive
    }
    print(f"{col:<20} {avg*100:>7.1f}% {best*100:>7.1f}% "
          f"{worst*100:>7.1f}% {pct_positive:>9.1f}%")
print()

# -----------------------------------------------
# SAVE SUMMARY
# -----------------------------------------------

summary = pd.DataFrame({
    "Total_Return_Pct": (total_return * 100).round(1),
    "Annualized_Return_Pct": (annualized_return * 100).round(1),
    "Volatility_Pct": (volatility * 100).round(1),
    "Sharpe_Ratio": sharpe.round(2),
    "Max_Drawdown_Pct": (max_dd * 100).round(1),
    "Rolling_1yr_Avg_Pct": pd.Series(
        {k: v["avg"]*100 for k, v in rolling_stats.items()}
    ).round(1),
    "Rolling_1yr_Pct_Positive": pd.Series(
        {k: v["pct_positive"] for k, v in rolling_stats.items()}
    ).round(1)
})

output_path = os.path.join(script_dir, "..", "data",
                           "analysis_summary_v2.csv")
summary.to_csv(output_path)
print("Summary saved to analysis_summary_v2.csv")
print()
print(summary.to_string())