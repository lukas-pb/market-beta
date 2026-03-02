# Market Beta Dynamics: Constant vs. Regime-Dependent Exposure

## 📌 Project Overview
This project investigates a fundamental question in finance: **Does market beta stay constant, or does it change when volatility spikes?** Using S&P 500 firm data from 2010 to 2024, this study tests the "Constant Beta" assumption of the Capital Asset Pricing Model (CAPM). By comparing normal versus high-volatility periods, we demonstrate that market exposure is state-dependent, with many assets significantly amplifying market risk during periods of stress.

## 🚀 Key Findings
* **Widespread Non-Constancy:** Approximately **44.6%** of S&P 500 stocks show a statistically significant change in beta during high-volatility regimes.
* **Risk Amplification:** The effect is asymmetric; 35.2% of the sample act as **amplifiers** (beta increases), while only 9.4% act as **defensive** (beta decreases).
* **Sector-Driven Patterns:** Beta shifts are not random; they align with business models. Cyclical sectors (Financials, Discretionary) often amplify risk, while stable sectors show more defensive behavior.

---

## 📊 Data & Methodology

### The Dataset
* **Assets:** S&P 500 constituents (Wikipedia/Yahoo Finance).
* **Market Proxy:** SPY ETF.
* **Timeframe:** 2010 – 2024 (Daily log returns).
* **Grouping:** Classified by GICS Sectors.

### The Empirical Model
We estimate a conditional regression to measure how beta changes across regimes:

$$R_{i,t} = \alpha_i + \beta_i R_{m,t} + \gamma_i (R_{m,t} \cdot D_t) + \varepsilon_{i,t}$$

**Where:**
* $R_{i,t}$: Daily return of stock $i$.
* $R_{m,t}$: Daily return of the market (SPY).
* $D_t$: Dummy variable (1 if 21-day rolling volatility is "High", 0 otherwise).
* $\beta_i$: Market beta during normal periods.
* $\gamma_i$: The **change** in market beta during high-volatility periods.

**Statistical Inference:** All regressions use **HC3 heteroskedasticity-consistent standard errors** to account for the volatile nature of financial time series.

---

## 📈 Results & Interpretation

### 1. Volatility Regimes
The model utilizes a 21-day rolling volatility measure of SPY returns to identify market states. This allows for a clear distinction between "Normal" market conditions and "High-Stress" episodes across the 2010–2024 sample period, providing the basis for the dummy variable $D_t$.

### 2. Hypothesis Testing
We test the null hypothesis $H_0: \gamma = 0$. 
* **Significant Amplifiers ($\gamma > 0$):** Firms that become more sensitive to market movements during crises.
* **Significant Hedges ($\gamma < 0$):** Firms that become less sensitive, providing a relative "cushion" during market stress.



### 3. Economic Mechanisms
* **Cyclicality:** Pro-cyclical revenues lead to increased market sensitivity during uncertainty.
* **Cashflow Stability:** Defensive sectors (Utilities, Staples) maintain more predictable earnings, leading to lower or negative gamma.
* **Risk Repricing:** During stress, the market reprices risk premia and liquidity, affecting sectors disproportionately.

---

## 🛠️ Setup and Usage

1. **Clone the Repo:**
   ```bash
   git clone [https://github.com/lukas-pb/market-beta.git](https://github.com/lukas-pb/market-beta.git)