import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os

# -----------------------------------------------
# SETUP — Load data and set chart style
# -----------------------------------------------

script_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(script_dir, "..", "data", "stock_prices.csv")
output_dir = os.path.join(script_dir, "..", "output")

# Load the price data
df = pd.read_csv(data_path, index_col=0, parse_dates=True)

# Calculate daily returns
daily_returns = df.pct_change().dropna()

# -----------------------------------------------
# WHY WE SET STYLE:
# matplotlib default charts look like student homework
# We apply a clean style and custom colors
# so our charts look professional
# -----------------------------------------------

plt.style.use("seaborn-v0_8-whitegrid")

# Custom color for each sector — chosen deliberately
# not default blue/orange/green
colors = {
    "Infosys_IT": "#2196F3",      # Blue — tech
    "HDFC_Bank": "#F44336",       # Red — banking
    "Sun_Pharma": "#4CAF50",      # Green — health
    "Maruti_Auto": "#FF9800",     # Orange — auto
    "HUL_FMCG": "#9C27B0"        # Purple — consumer
}

# -----------------------------------------------
# CHART 1: Cumulative Returns Over Time
# -----------------------------------------------
# This shows the journey of Rs.100 invested
# in each sector from Jan 2020 to Jan 2026
# It makes the COVID crash and recovery visible

# (1 + daily_returns) converts % to multiplier
# .cumprod() multiplies all daily multipliers together
# This gives us cumulative growth from day 1
cumulative_returns = (1 + daily_returns).cumprod()

# Multiply by 100 so we start at Rs.100
# Makes it easy to read — "Rs.100 became Rs.420"
cumulative_returns = cumulative_returns * 100

fig, ax = plt.subplots(figsize=(14, 7))

# Plot each stock as a separate line
for column in cumulative_returns.columns:
    ax.plot(
        cumulative_returns.index,
        cumulative_returns[column],
        label=column,
        color=colors[column],
        linewidth=2
    )

# Add a horizontal line at Rs.100
# This is the starting value — anything above
# this line is profit, below is loss
ax.axhline(
    y=100,
    color="black",
    linestyle="--",
    linewidth=1,
    alpha=0.5,
    label="Starting Value (Rs.100)"
)

# Add annotation for COVID crash
# This adds the story directly on the chart
import pandas as pd
ax.annotate(
    "COVID Crash\nMarch 2020",
    xy=(pd.Timestamp("2020-03-23"), 60),
    xytext=(pd.Timestamp("2020-06-01"), 50),
    fontsize=9,
    color="red",
    arrowprops=dict(arrowstyle="->", color="red")
)

ax.set_title(
    "Growth of Rs.100 Invested in Indian Sectors (2020-2026)\n"
    "Sun Pharma delivered 4.2x returns — best among all sectors",
    fontsize=14,
    fontweight="bold",
    pad=15
)
ax.set_xlabel("Date", fontsize=12)
ax.set_ylabel("Value of Rs.100 Investment", fontsize=12)
ax.legend(loc="upper left", fontsize=10)
ax.yaxis.set_major_formatter(mticker.FormatStrFormatter("Rs.%.0f"))

plt.tight_layout()
chart1_path = os.path.join(output_dir, "chart1_cumulative_returns.png")
plt.savefig(chart1_path, dpi=150, bbox_inches="tight")
plt.close()
print("Chart 1 saved")

# -----------------------------------------------
# CHART 2: Total Return vs Volatility Scatter Plot
# -----------------------------------------------
# This is the risk-return tradeoff chart
# X axis = risk (volatility)
# Y axis = reward (total return)
# Ideal position = top left (high return, low risk)

total_return = (1 + daily_returns).prod() - 1
volatility = daily_returns.std() * (252 ** 0.5)

fig, ax = plt.subplots(figsize=(10, 7))

for stock in df.columns:
    ax.scatter(
        volatility[stock] * 100,
        total_return[stock] * 100,
        color=colors[stock],
        s=200,        # size of dot
        zorder=5      # draw on top
    )
    # Label each dot with stock name
    ax.annotate(
        stock,
        xy=(volatility[stock] * 100, total_return[stock] * 100),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=10,
        fontweight="bold",
        color=colors[stock]
    )

ax.set_title(
    "Risk vs Return: Indian Sectors (2020-2026)\n"
    "Top-left = ideal (high return, low risk)",
    fontsize=14,
    fontweight="bold"
)
ax.set_xlabel("Annualized Volatility / Risk (%)", fontsize=12)
ax.set_ylabel("Total Return (%)", fontsize=12)

# Add quadrant lines to make it easier to read
ax.axhline(y=total_return.mean() * 100, color="gray",
           linestyle="--", alpha=0.5, label="Average Return")
ax.axvline(x=volatility.mean() * 100, color="gray",
           linestyle=":", alpha=0.5, label="Average Risk")
ax.legend(fontsize=10)

plt.tight_layout()
chart2_path = os.path.join(output_dir, "chart2_risk_return.png")
plt.savefig(chart2_path, dpi=150, bbox_inches="tight")
plt.close()
print("Chart 2 saved")

# -----------------------------------------------
# CHART 3: Sharpe Ratio Bar Chart
# -----------------------------------------------
# This is the single most important chart
# It shows risk-adjusted performance
# One bar per sector, sorted best to worst

risk_free_rate = 0.06
annualized_return = (1 + total_return) ** (1/6) - 1
sharpe = (annualized_return - risk_free_rate) / volatility
sharpe_sorted = sharpe.sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(10, 6))

bar_colors = [colors[s] for s in sharpe_sorted.index]

bars = ax.bar(
    sharpe_sorted.index,
    sharpe_sorted.values,
    color=bar_colors,
    edgecolor="white",
    linewidth=0.5
)

# Add value labels on each bar
for bar, value in zip(bars, sharpe_sorted.values):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.01,
        f"{value:.2f}",
        ha="center",
        va="bottom",
        fontsize=11,
        fontweight="bold"
    )

# Add reference line at 0
# Anything below 0 = worse than fixed deposit
ax.axhline(y=0, color="black", linewidth=1)
ax.text(
    4.5, 0.02,
    "Below 0 = worse than FD",
    fontsize=9,
    color="red"
)

ax.set_title(
    "Sharpe Ratio by Sector (2020-2026)\n"
    "Higher = better return per unit of risk taken",
    fontsize=14,
    fontweight="bold"
)
ax.set_xlabel("Sector", fontsize=12)
ax.set_ylabel("Sharpe Ratio", fontsize=12)
ax.set_xticklabels(sharpe_sorted.index, rotation=15)

plt.tight_layout()
chart3_path = os.path.join(output_dir, "chart3_sharpe_ratio.png")
plt.savefig(chart3_path, dpi=150, bbox_inches="tight")
plt.close()
print("Chart 3 saved")

# -----------------------------------------------
# CHART 4: Correlation Heatmap
# -----------------------------------------------
# Correlation shows how sectors move together
# 1.0 = move in perfect sync
# 0.0 = move independently
# -1.0 = move in opposite directions
# For portfolio diversification you WANT
# low correlation between sectors

import seaborn as sns

correlation = daily_returns.corr()

fig, ax = plt.subplots(figsize=(9, 7))

sns.heatmap(
    correlation,
    annot=True,          # show numbers in each cell
    fmt=".2f",           # 2 decimal places
    cmap="RdYlGn",       # Red = low, Yellow = medium, Green = high
    vmin=0,              # minimum value for color scale
    vmax=1,              # maximum value for color scale
    square=True,
    linewidths=0.5,
    ax=ax
)

ax.set_title(
    "Sector Correlation Matrix (2020-2026)\n"
    "Low correlation = better diversification",
    fontsize=14,
    fontweight="bold"
)

plt.tight_layout()
chart4_path = os.path.join(output_dir, "chart4_correlation.png")
plt.savefig(chart4_path, dpi=150, bbox_inches="tight")
plt.close()
print("Chart 4 saved")

print("\nAll charts saved to output/ folder")
print("Check output/ folder to view them")