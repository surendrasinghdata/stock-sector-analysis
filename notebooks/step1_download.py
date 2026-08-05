# We import yfinance which connects to Yahoo Finance
# and downloads real stock price data for free
import yfinance as yf

# We import pandas to store and manipulate the data
# Think of pandas as Excel inside Python
import pandas as pd

# We import os to handle file paths
# This makes sure our script works regardless of
# which folder it is run from
import os

# -----------------------------------------------
# STEP 1: Define which stocks we want to download
# -----------------------------------------------

# This is a Python dictionary
# Left side = a name we choose (human readable label)
# Right side = Yahoo Finance ticker symbol for that stock
# .NS suffix tells Yahoo Finance this is an NSE India stock
stocks = {
    "Infosys_IT": "INFY.NS",
    "HDFC_Bank": "HDFCBANK.NS",
    "Sun_Pharma": "SUNPHARMA.NS",
    "Maruti_Auto": "MARUTI.NS",
    "HUL_FMCG": "HINDUNILVR.NS"
}

# -----------------------------------------------
# STEP 2: Define the time period
# -----------------------------------------------

# We want 5 years of data
# start = first date to download from
# end = last date to download to
start_date = "2020-01-01"
end_date = "2026-01-01"

# -----------------------------------------------
# STEP 3: Download the data
# -----------------------------------------------

# We create an empty dictionary to store data
# for each stock after downloading
all_data = {}

# We loop through each stock in our dictionary
# name = "Infosys_IT", "HDFC_Bank" etc
# ticker = "INFY.NS", "HDFCBANK.NS" etc
for name, ticker in stocks.items():
    print(f"Downloading {name} ({ticker})...")

    # yf.download() connects to Yahoo Finance
    # and returns a table of daily price data
    # Columns include: Open, High, Low, Close, Volume
    # We only need "Close" price for our analysis
    data = yf.download(ticker, start=start_date, end=end_date)

    # We extract only the "Close" column
    # Close price = the final price at end of trading day
    # This is the standard price used for return calculations
    all_data[name] = data["Close"].squeeze()

    print(f"Downloaded {len(data)} days of data for {name}")

# -----------------------------------------------
# STEP 4: Combine all stocks into one table
# -----------------------------------------------

# pd.DataFrame(all_data) combines all individual
# stock series into one table where:
# Each row = one trading day
# Each column = one stock's closing price
df = pd.DataFrame(all_data)

# Print first 5 rows to verify data looks correct
print("\nFirst 5 rows of data:")
print(df.head())

# Print shape — how many rows and columns
print(f"\nData shape: {df.shape}")
print(f"This means {df.shape[0]} trading days and {df.shape[1]} stocks")

# -----------------------------------------------
# STEP 5: Save the data to a CSV file
# -----------------------------------------------

# os.path.dirname(__file__) gets the folder
# where this script is located (notebooks/)
# We then go one level up (..) to reach project root
# Then into the data/ folder
script_dir = os.path.dirname(os.path.abspath(__file__))
output_path = os.path.join(script_dir, "..", "data", "stock_prices.csv")

# Save the dataframe as a CSV file
df.to_csv(output_path)
print(f"\nData saved to {output_path}")