import yfinance as yf
import pandas as pd


ticker = "AAPL"

data = yf.download(
    ticker,
    start="2020-01-01",
    end="2025-01-01",
    auto_adjust=True
)

# Fix MultiIndex columns
if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)

# Keep only required columns
data = data[["Open", "High", "Low", "Close", "Volume"]]

# Remove missing values
data = data.dropna()

# Save cleaned data
data.to_csv("data/aapl.csv")

print(data.head())
print("\nData saved successfully.")