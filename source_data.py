# ============================================================
# 1. PURPOSE
# ============================================================
# This script downloads sector classification from wikipedia, S&P 500 prices from yfinance 
# and constructs a clean panel of daily log returns for beta estimation.

# ============================================================
# 2. IMPORTS
# ============================================================

import yfinance as yf
import pandas as pd
import csv
import lxml
import requests
import os
from io import StringIO

# ============================================================
# 3. DOWNLOAD SECTOR CLASSIFICATION DATA FROM WIKIPEDIA
# ============================================================

os.environ["NUMEXPR_MAX_THREADS"] = "1"

url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"

# Set a browser-like User-Agent
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)

# Parse HTML tables
tables = pd.read_html(StringIO(response.text))
sp500_table = tables[0]

# Standardize tickers once
sp500_table['ticker'] = sp500_table['Symbol'].str.replace('.', '-', regex=False)

tickers = sp500_table['ticker'].tolist()

sector_map = sp500_table[['ticker', 'GICS Sector']].rename(
    columns={'GICS Sector' : 'sector'}
)

#Save sector map for later use
sector_map.to_csv("data/metadata/sector_map.csv", index=False)

# ============================================================
# 4. DOWNLOAD S&P 500 PRICES FROM YFINANCE
# ============================================================
# Download daily closing prices for all S&P 500 stocks
# This will form the basis for computing log returns and market betas

prices = yf.download(
    tickers=tickers,
    start="2010-01-01",
    end="2024-12-31",
    auto_adjust=True,
    progress=True
)

if prices.empty:
    raise ValueError("Download failed: prices is empty")

stock_prices = prices["Close"]

failed = stock_prices.columns[stock_prices.isna().all()]
print(f"Dropping {len(failed)} failed tickers")

stock_prices = stock_prices.drop(columns=failed)

spy = yf.download(
    "SPY",
    start="2010-01-01",
    end="2024-12-31",
    auto_adjust=True,
    progress=False
)

spy = spy[["Close"]]
spy.columns = ["SPY"]

price_df = stock_prices.join(spy, how="inner")
price_df = price_df.sort_index()

output_path = os.path.join("data", "raw", "full503.csv")
price_df.to_csv(output_path, index=True)

# ============================================================
# 5. OUTPUT
# ============================================================

print("Saved cleaned CSV to data/raw/full503.csv")
