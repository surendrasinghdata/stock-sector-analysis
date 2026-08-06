# Nifty Sector Analysis — Indian Stock Market (2020-2026)

**Tools:** Python, Pandas, yfinance, Matplotlib, Seaborn
**Data Source:** Yahoo Finance API — actual NSE Nifty sector indices
**Period:** January 2020 to January 2026 — 1,470 trading days

---

## Business Question

Which Indian stock market sector delivered the best
risk-adjusted returns over the 2020-2026 period,
and what does the data tell us about sector behavior
across different market conditions?

---

## Data Used

Actual Nifty sector indices — not individual stocks.
Individual stocks carry company-specific risk that
distorts sector-level conclusions.

| Sector | Index | Symbol |
|---|---|---|
| IT | Nifty IT | ^CNXIT |
| Banking | Nifty Bank | ^NSEBANK |
| Pharma | Nifty Pharma | ^CNXPHARMA |
| Auto | Nifty Auto | ^CNXAUTO |
| FMCG | Nifty FMCG | ^CNXFMCG |

---

## Key Findings

### 1. Nifty Auto was the top performer
241% total return — highest of all sectors.
Rs.1,00,000 invested in January 2020 became
Rs.3,41,000 by January 2026.
Post-COVID pent-up demand and EV transition
drove sustained outperformance from 2023 onwards.

### 2. Nifty Pharma was the safest high-return sector
182% total return with the lowest maximum drawdown
of only -23.6%. During COVID when all sectors
crashed, Pharma fell the least and recovered fastest.
Best choice for risk-averse investors who still
want above-average returns.

### 3. Nifty Bank had the worst risk profile
83.6% total return — second lowest.
Maximum drawdown of -47.4% — worst of all sectors.
Sharpe Ratio of only 0.19.
RBI regulatory actions and HDFC-HDFC Bank merger
uncertainty suppressed performance through 2022-2023.

### 4. Rolling returns reveal IT's hidden danger
Nifty IT was positive in only 68.5% of all
1-year holding windows — lowest consistency.
An investor who bought IT at peak in late 2021
would have faced -27.8% loss over the next year.
Static total return figures hide this risk.

### 5. Nifty Bank was the most consistent short-term
Despite worst total return, Nifty Bank was positive
in 95.6% of all 1-year windows — highest consistency.
This contradiction shows why multiple metrics matter.

### 6. Sectors are moderately correlated
Correlation ranges from 0.38 to 0.69.
Bank and Auto have the highest correlation (0.69)
suggesting they respond similarly to economic cycles.
Pharma has the lowest correlation with Bank (0.38)
making it the best diversification pair with banking.

---

## Metrics Explained

**Total Return** — growth of investment over full period

**Annualized Volatility** — standard deviation of daily
returns multiplied by sqrt(252). Measures daily
price unpredictability.

**Sharpe Ratio** — (annualized return minus 6% risk-free
rate) divided by volatility. Higher = better return
per unit of risk. Risk-free rate: 6% RBI repo rate
average during 2020-2026.

**Maximum Drawdown** — largest peak-to-trough loss.
Answers: what is the worst loss an investor would
have faced if they bought at the peak?

**Rolling 1-Year Returns** — return calculated for
every possible 1-year window in the dataset.
More honest than fixed start-date returns because
it shows performance across all market conditions.

---

## Analytical Decisions

1. Used Nifty sector indices not individual stocks.
   Individual stocks carry company-specific risk
   that distorts sector-level conclusions.

2. Start date January 2020 chosen deliberately to
   capture the full COVID market cycle.

3. Risk-free rate set at 6% based on RBI repo rate
   average during 2020-2026 period.

4. Used price return data from Yahoo Finance.
   Minor variations from NSE official figures may
   exist due to methodology differences. Total
   return indices including dividends would show
   higher absolute numbers especially for FMCG
   and Bank which pay higher dividends.

5. Rolling returns use 252-day window (1 trading year)
   applied across the full dataset.

---

## Limitations

- Analysis period includes COVID which was an
  exceptional event. Pharma outperformance and
  Auto underperformance during 2020 are partly
  COVID-driven and may not repeat.

- Nifty indices are price return indices and
  exclude dividend income. FMCG and Bank sectors
  pay higher dividends — their total returns
  including dividends would be higher than shown.

- Past performance does not predict future returns.
  Sector leadership changes across market cycles.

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

Data downloads automatically from Yahoo Finance.
Charts saved to output/ folder.

---

## Visualizations

![Cumulative Returns](output/chart1_cumulative_returns.png)
![Risk vs Return](output/chart2_risk_return.png)
![Maximum Drawdown](output/chart3_max_drawdown.png)
![Rolling Returns](output/chart4_rolling_returns.png)
![Correlation Matrix](output/chart5_correlation.png)