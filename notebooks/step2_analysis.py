import pandas as pd
import numpy as np
import os

# -----------------------------------------------
# STEP 1: Load the data we saved in step 1
# -----------------------------------------------

# os.path.dirname(__file__) finds the folder
# where this script lives (notebooks/)
# We go one level up (..) to reach project root
# Then into data/ folder to find our CSV
script_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(script_dir, "..", "data", "stock_prices.csv")

# pd.read_csv loads the CSV into a pandas DataFrame
# index_col=0 tells pandas the first column (Date)
# should be used as the row index not a data column
# parse_dates=True converts the date strings into
# actual Python date objects so pandas can work with them
df = pd.read_csv(data_path, index_col=0, parse_dates=True)

print("Data loaded successfully")
print(f"Shape: {df.shape}")
print(f"Date range: {df.index[0]} to {df.index[-1]}")
print()

# -----------------------------------------------
# STEP 2: Calculate Daily Returns
# -----------------------------------------------

# pct_change() calculates percentage change
# between each row and the previous row
# Formula: (today_price - yesterday_price) / yesterday_price * 100
# This tells us how much each stock moved each day
# in percentage terms
daily_returns = df.pct_change()

# Drop the first row which is NaN
# because day 1 has no previous day to compare to
daily_returns = daily_returns.dropna()

print("Daily Returns - First 5 rows:")
print(daily_returns.head())
print()

# -----------------------------------------------
# STEP 3: Calculate Total Return Over Full Period
# -----------------------------------------------

# This answers: if you invested Rs.100 on Jan 1 2020
# how much would you have on Jan 1 2026?

# (1 + daily_return) converts percentage to multiplier
# e.g. 2% return = 1.02 multiplier
# .prod() multiplies all daily multipliers together
# - 1 converts back to percentage
total_return = (1 + daily_returns).prod() - 1

print("Total Return (2020-2026):")
for stock, ret in total_return.items():
    print(f"  {stock}: {ret*100:.1f}%")
print()

# -----------------------------------------------
# STEP 4: Calculate Annualized Volatility
# -----------------------------------------------

# Volatility = standard deviation of daily returns
# std() calculates how much returns vary day to day
# Higher std = more unpredictable = more risky
# * 252 because there are 252 trading days in a year
# * sqrt(252) converts daily volatility to annual
# This is the standard formula used by all financial analysts
volatility = daily_returns.std() * (252 ** 0.5)

print("Annualized Volatility (Risk):")
for stock, vol in volatility.items():
    print(f"  {stock}: {vol*100:.1f}%")
print()

# -----------------------------------------------
# STEP 5: Calculate Sharpe Ratio
# -----------------------------------------------

# Sharpe Ratio = Return / Risk
# It answers: how much return did you get
# for every unit of risk you took?
# Higher Sharpe = better risk-adjusted performance
# Risk-free rate in India is approximately 6%
# (based on RBI repo rate during this period)
risk_free_rate = 0.06

# Annualized return = total return divided by 6 years
annualized_return = (1 + total_return) ** (1/6) - 1

sharpe = (annualized_return - risk_free_rate) / volatility

print("Sharpe Ratio (higher = better risk-adjusted return):")
for stock, s in sharpe.items():
    print(f"  {stock}: {s:.2f}")
print()

# -----------------------------------------------
# STEP 6: Save summary to CSV
# -----------------------------------------------

summary = pd.DataFrame({
    "Total_Return_Pct": (total_return * 100).round(1),
    "Annualized_Return_Pct": (annualized_return * 100).round(1),
    "Volatility_Pct": (volatility * 100).round(1),
    "Sharpe_Ratio": sharpe.round(2)
})

output_path = os.path.join(script_dir, "..", "data", "analysis_summary.csv")
summary.to_csv(output_path)
print("Summary saved:")
print(summary)