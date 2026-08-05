# Indian Stock Market Sector Analysis (2020-2026)

**Tools:** Python, Pandas, yfinance, Matplotlib, Seaborn
**Data Source:** Yahoo Finance API (real NSE data, downloaded automatically)
**Period:** January 2020 to January 2026 — 1,487 trading days

---

## Business Question

Which Indian stock market sector delivered the best
risk-adjusted returns over the 2020-2026 period,
and what does this tell us about sector behavior
during and after COVID?

---

## Sectors Analyzed

| Sector | Stock | Symbol |
|---|---|---|
| IT | Infosys | INFY.NS |
| Banking | HDFC Bank | HDFCBANK.NS |
| Pharma | Sun Pharma | SUNPHARMA.NS |
| Auto | Maruti Suzuki | MARUTI.NS |
| FMCG | Hindustan Unilever | HINDUNILVR.NS |

---

## Key Findings

### 1. Sun Pharma was the clear winner
320.8% total return — highest of all sectors.
Rs.1,00,000 invested in January 2020 became
Rs.4,20,800 by January 2026.
COVID created massive global demand for Indian
pharmaceuticals. Sun Pharma captured this
structural tailwind.

### 2. HUL failed to beat a fixed deposit
32.3% total return over 6 years.
Sharpe Ratio of -0.05 — negative.
This means HUL gave less return than a 6% bank
fixed deposit while still exposing investors to
stock market risk. Classic defensive stock trap.

### 3. Sun Pharma had high return AND low risk
Volatility of 24.8% — second lowest of all sectors.
Sharpe Ratio of 0.85 — nearly double the next best.
This combination of high return with below-average
risk is rare and is exactly what investors seek.

### 4. All sectors are lowly correlated
Correlation between sectors ranges from 0.23 to 0.40.
This means holding all 5 sectors together provides
genuine diversification — they do not all crash
or rise simultaneously.

### 5. HDFC Bank disappointed despite brand strength
India's largest private bank delivered only 63.7%
return over 6 years. RBI regulatory actions and
merger-related uncertainty suppressed the stock
through 2022-2023.

---

## Metrics Used

**Total Return** — how much the investment grew
over the full period

**Annualized Volatility** — standard deviation of
daily returns multiplied by sqrt(252). Measures
how unpredictable the stock is day to day.

**Sharpe Ratio** — (annualized return minus
risk-free rate) divided by volatility. Measures
return per unit of risk. Risk-free rate used: 6%
(approximate RBI repo rate during this period)

**Correlation Matrix** — measures how similarly
two sectors move. Low correlation = better
portfolio diversification.

---

## Analytical Decisions

1. Used individual stocks (Infosys, HDFC Bank etc.)
   as sector proxies rather than Nifty sector indices
   because individual stocks provide cleaner single-
   company narratives for portfolio analysis

2. Risk-free rate set at 6% based on RBI repo rate
   average during 2020-2026 period

3. Used closing price (not adjusted close) for
   simplicity — dividend adjustments would change
   absolute numbers but not relative sector rankings

4. Start date January 2020 chosen deliberately to
   capture the full COVID market cycle from
   pre-crash through recovery

---

## How To Run

```bash
git clone https://github.com/surendrasinghdata/stock-sector-analysis
cd stock-sector-analysis
python3 -m venv venv
source venv/bin/activate
pip install yfinance pandas matplotlib seaborn
python3 notebooks/step1_download.py
python3 notebooks/step2_analysis.py
python3 notebooks/step3_charts.py
```

Charts will be saved to the output/ folder.

---

## Visualizations

![Cumulative Returns](output/chart1_cumulative_returns.png)
![Risk vs Return](output/chart2_risk_return.png)
![Sharpe Ratio](output/chart3_sharpe_ratio.png)
![Correlation Matrix](output/chart4_correlation.png)