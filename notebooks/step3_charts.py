import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os

# -----------------------------------------------
# SETUP
# -----------------------------------------------

script_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(script_dir, "..", "data",
                         "nifty_sector_data.csv")
output_dir = os.path.join(script_dir, "..", "output")

df = pd.read_csv(data_path, index_col=0, parse_dates=True)
daily_returns = df.pct_change().dropna()

plt.style.use("seaborn-v0_8-whitegrid")

colors = {
    "Nifty_IT": "#2196F3",
    "Nifty_Bank": "#F44336",
    "Nifty_Pharma": "#4CAF50",
    "Nifty_Auto": "#FF9800",
    "Nifty_FMCG": "#9C27B0"
}

# -----------------------------------------------
# CHART 1: CUMULATIVE RETURNS
# -----------------------------------------------

cumulative = (1 + daily_returns).cumprod() * 100

fig, ax = plt.subplots(figsize=(14, 7))

for col in cumulative.columns:
    ax.plot(cumulative.index, cumulative[col],
            label=col, color=colors[col], linewidth=2)

ax.axhline(y=100, color="black", linestyle="--",
           linewidth=1, alpha=0.5, label="Starting Value")

ax.annotate(
    "COVID Crash\nMarch 2020",
    xy=(pd.Timestamp("2020-03-24"), 75),
    xytext=(pd.Timestamp("2020-07-01"), 60),
    fontsize=9, color="red",
    arrowprops=dict(arrowstyle="->", color="red")
)

# Add final value labels at end of each line
for col in cumulative.columns:
    final_val = cumulative[col].iloc[-1]
    ax.annotate(
        f"{final_val:.0f}",
        xy=(cumulative.index[-1], final_val),
        xytext=(5, 0),
        textcoords="offset points",
        fontsize=9,
        color=colors[col],
        fontweight="bold"
    )

ax.set_title(
    "Growth of Rs.100 Invested in Nifty Sectors (2020-2026)\n"
    "Nifty Auto delivered 3.4x returns — best among all sectors",
    fontsize=14, fontweight="bold", pad=15
)
ax.set_xlabel("Date", fontsize=12)
ax.set_ylabel("Value of Rs.100 Investment", fontsize=12)
ax.legend(loc="upper left", fontsize=10)
ax.yaxis.set_major_formatter(
    mticker.FormatStrFormatter("Rs.%.0f"))

plt.tight_layout()
plt.savefig(os.path.join(output_dir,
            "chart1_cumulative_returns.png"),
            dpi=150, bbox_inches="tight")
plt.close()
print("Chart 1 saved — Cumulative Returns")

# -----------------------------------------------
# CHART 2: RISK vs RETURN SCATTER
# with drawdown as bubble size
# -----------------------------------------------

total_return = (1 + daily_returns).prod() - 1
annualized_return = (1 + total_return) ** (1/6) - 1
volatility = daily_returns.std() * (252 ** 0.5)

def max_drawdown(returns):
    cumulative = (1 + returns).cumprod()
    rolling_max = cumulative.cummax()
    drawdown = (cumulative - rolling_max) / rolling_max
    return drawdown.min()

max_dd = daily_returns.apply(max_drawdown)

fig, ax = plt.subplots(figsize=(11, 8))

for stock in df.columns:
    # Bubble size = absolute max drawdown
    # Larger bubble = deeper crash = more dangerous
    size = abs(max_dd[stock]) * 3000

    ax.scatter(
        volatility[stock] * 100,
        total_return[stock] * 100,
        color=colors[stock],
        s=size,
        alpha=0.7,
        zorder=5
    )
    ax.annotate(
        f"{stock}\n({max_dd[stock]*100:.1f}% max drawdown)",
        xy=(volatility[stock] * 100,
            total_return[stock] * 100),
        xytext=(8, 5),
        textcoords="offset points",
        fontsize=9,
        fontweight="bold",
        color=colors[stock]
    )

ax.set_title(
    "Risk vs Return: Nifty Sectors (2020-2026)\n"
    "Bubble size = Maximum Drawdown (larger = more dangerous)",
    fontsize=14, fontweight="bold"
)
ax.set_xlabel("Annualized Volatility (%)", fontsize=12)
ax.set_ylabel("Total Return (%)", fontsize=12)

ax.axhline(y=total_return.mean() * 100, color="gray",
           linestyle="--", alpha=0.5, label="Average Return")
ax.axvline(x=volatility.mean() * 100, color="gray",
           linestyle=":", alpha=0.5, label="Average Volatility")
ax.legend(fontsize=10)

plt.tight_layout()
plt.savefig(os.path.join(output_dir,
            "chart2_risk_return.png"),
            dpi=150, bbox_inches="tight")
plt.close()
print("Chart 2 saved — Risk vs Return")

# -----------------------------------------------
# CHART 3: MAXIMUM DRAWDOWN BAR CHART
# -----------------------------------------------

max_dd_sorted = max_dd.sort_values()

fig, ax = plt.subplots(figsize=(10, 6))

bar_colors = [colors[s] for s in max_dd_sorted.index]
bars = ax.bar(max_dd_sorted.index,
              max_dd_sorted.values * 100,
              color=bar_colors,
              edgecolor="white")

for bar, value in zip(bars, max_dd_sorted.values):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() / 2,
        f"{value*100:.1f}%",
        ha="center", va="center",
        fontsize=11, fontweight="bold",
        color="white"
    )

ax.axhline(y=0, color="black", linewidth=1)
ax.set_title(
    "Maximum Drawdown by Nifty Sector (2020-2026)\n"
    "Worst peak-to-trough loss an investor would have faced",
    fontsize=14, fontweight="bold"
)
ax.set_xlabel("Sector", fontsize=12)
ax.set_ylabel("Maximum Drawdown (%)", fontsize=12)
ax.set_xticklabels(max_dd_sorted.index, rotation=15)

plt.tight_layout()
plt.savefig(os.path.join(output_dir,
            "chart3_max_drawdown.png"),
            dpi=150, bbox_inches="tight")
plt.close()
print("Chart 3 saved — Maximum Drawdown")

# -----------------------------------------------
# CHART 4: ROLLING 1-YEAR RETURNS
# -----------------------------------------------

rolling_1yr = daily_returns.rolling(252).apply(
    lambda x: (1 + x).prod() - 1
) * 100

fig, ax = plt.subplots(figsize=(14, 7))

for col in rolling_1yr.columns:
    ax.plot(rolling_1yr.index, rolling_1yr[col],
            label=col, color=colors[col],
            linewidth=1.5, alpha=0.8)

ax.axhline(y=0, color="black", linewidth=1.5,
           linestyle="--")
ax.fill_between(rolling_1yr.index, 0,
                rolling_1yr.min(axis=1),
                alpha=0.05, color="red",
                label="Loss zone")

ax.set_title(
    "Rolling 1-Year Returns by Nifty Sector (2020-2026)\n"
    "Shows return for every possible 1-year holding period",
    fontsize=14, fontweight="bold"
)
ax.set_xlabel("Date (end of 1-year window)", fontsize=12)
ax.set_ylabel("1-Year Return (%)", fontsize=12)
ax.legend(loc="upper right", fontsize=10)
ax.yaxis.set_major_formatter(
    mticker.FormatStrFormatter("%.0f%%"))

plt.tight_layout()
plt.savefig(os.path.join(output_dir,
            "chart4_rolling_returns.png"),
            dpi=150, bbox_inches="tight")
plt.close()
print("Chart 4 saved — Rolling Returns")

# -----------------------------------------------
# CHART 5: CORRELATION HEATMAP
# -----------------------------------------------

correlation = daily_returns.corr()

fig, ax = plt.subplots(figsize=(9, 7))

sns.heatmap(
    correlation,
    annot=True, fmt=".2f",
    cmap="RdYlGn",
    vmin=0, vmax=1,
    square=True,
    linewidths=0.5,
    ax=ax
)

ax.set_title(
    "Sector Correlation Matrix (2020-2026)\n"
    "Low correlation = better portfolio diversification",
    fontsize=14, fontweight="bold"
)

plt.tight_layout()
plt.savefig(os.path.join(output_dir,
            "chart5_correlation.png"),
            dpi=150, bbox_inches="tight")
plt.close()
print("Chart 5 saved — Correlation")

print("\nAll 5 charts saved to output/ folder")