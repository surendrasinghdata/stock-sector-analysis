import yfinance as yf
import pandas as pd
import os

print("Downloading Nifty Sector Index data...")
print("Using actual NSE sector indices — not individual stocks")
print()

# -----------------------------------------------
# NIFTY SECTOR INDICES
# These are the official NSE sector indices
# tracked by millions of investors daily
# Much more accurate than individual stocks
# as sector proxies
# -----------------------------------------------

indices = {
    "Nifty_IT": "^CNXIT",
    "Nifty_Bank": "^NSEBANK",
    "Nifty_Pharma": "^CNXPHARMA",
    "Nifty_Auto": "^CNXAUTO",
    "Nifty_FMCG": "^CNXFMCG"
}

# Period chosen to capture full COVID market cycle:
# - Pre-COVID normal market (Jan 2020)
# - COVID crash (March 2020)
# - Recovery and bull run (2020-2022)
# - Rate hike correction (2022-2023)
# - Current market (2024-2025)
start_date = "2020-01-01"
end_date = "2026-01-01"

all_data = {}

for name, ticker in indices.items():
    print(f"Downloading {name} ({ticker})...")
    data = yf.download(ticker, start=start_date,
                       end=end_date, progress=False)
    all_data[name] = data["Close"].squeeze()
    print(f"  {len(data)} trading days downloaded")

print()

# Combine all indices into one DataFrame
df = pd.DataFrame(all_data)

# Drop rows where any index has missing data
# This ensures all indices have same trading days
before = len(df)
df = df.dropna()
after = len(df)
print(f"Rows before cleaning: {before}")
print(f"Rows after dropping missing: {after}")
print(f"Dropped {before - after} rows with missing data")
print()

print("First 5 rows:")
print(df.head())
print()
print(f"Date range: {df.index[0].date()} to {df.index[-1].date()}")
print(f"Total trading days: {len(df)}")

# Save to CSV
script_dir = os.path.dirname(os.path.abspath(__file__))
output_path = os.path.join(script_dir, "..", "data",
                           "nifty_sector_data.csv")
df.to_csv(output_path)
print(f"\nData saved to nifty_sector_data.csv")