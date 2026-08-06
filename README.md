# Nifty Sector Analysis — Indian Stock Market (2020-2026)

**Tools:** Python, Pandas, yfinance, Matplotlib, Seaborn
**Data Source:** Yahoo Finance API — actual NSE Nifty sector indices
**Period:** January 2020 to January 2026 — 1,470 trading days

## Business Question

Which Indian stock market sector delivered the best
risk-adjusted returns over the 2020-2026 period?

## Data Used

Actual Nifty sector indices — not individual stocks.

| Sector | Index | Symbol |
|---|---|---|
| IT | Nifty IT | ^CNXIT |
| Banking | Nifty Bank | ^NSEBANK |
| Pharma | Nifty Pharma | ^CNXPHARMA |
| Auto | Nifty Auto | ^CNXAUTO |
| FMCG | Nifty FMCG | ^CNXFMCG |

## Key Findings

1. Nifty Auto delivered 241% total return — highest of all sectors
2. Nifty Pharma had lowest maximum drawdown at -23.6% — safest sector
3. Nifty Bank had worst risk profile — -47.4% max drawdown, 0.19 Sharpe
4. Nifty IT was positive in only 68.5% of 1-year windows — hidden danger
5. Nifty Bank most consistent short-term — positive 95.6% of 1-year windows
6. Bank and Auto most correlated (0.69) — move together in economic cycles

## Metrics Used

- Total Return — growth over full period
- Annualized Volatility — daily price unpredictability
- Sharpe Ratio — return per unit of risk (risk-free rate 6%)
- Maximum Drawdown — worst peak-to-trough loss
- Rolling 1-Year Returns — return across all possible entry points

## Analytical Decisions

1. Used Nifty sector indices not individual stocks
2. Start date January 2020 captures full COVID cycle
3. Risk-free rate 6% based on RBI repo rate average
4. Price return data from Yahoo Finance
5. Rolling returns use 252-day window

## Limitations

- COVID period distorts pharma and auto sector performance
- Price return indices exclude dividends
- Past performance does not predict future returns

## How To Run

git clone https://github.com/surendrasinghdata/stock-sector-analysis
cd stock-sector-analysis
python3 -m venv venv
source venv/bin/activate
pip install yfinance pandas matplotlib seaborn
python3 notebooks/step1_download.py
python3 notebooks/step2_analysis.py
python3 notebooks/step3_charts.py

## Visualizations

![Cumulative Returns](output/chart1_cumulative_returns.png)
![Risk vs Return](output/chart2_risk_return.png)
![Maximum Drawdown](output/chart3_max_drawdown.png)
![Rolling Returns](output/chart4_rolling_returns.png)
![Correlation Matrix](output/chart5_correlation.png)
