import yfinance as yf
import pandas as pd


# 🔹 Fetch stock data
def get_stock_data(symbol):
    df = yf.download(symbol, period="3mo")

    # Fix for multi-level columns
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df.reset_index(inplace=True)
    return df


# 🔹 Process data (calculations)
def process_data(df):
    df = df.copy()

    # Daily Return
    df['Daily Return'] = (df['Close'] - df['Open']) / df['Open']

    # 7-day Moving Average
    df['7 Day MA'] = df['Close'].rolling(window=7).mean()

    # Volatility (extra feature)
    df['Volatility'] = df['Close'].pct_change().rolling(window=7).std()

    # Handle missing values
    df.fillna(0, inplace=True)

    return df


# 🔹 Summary data
def get_summary(df):
    return {
        "52_week_high": float(df['High'].max()),
        "52_week_low": float(df['Low'].min()),
        "average_close": float(df['Close'].mean())
    }


# 🔹 TEST (run this file directly)
if __name__ == "__main__":
    df = get_stock_data("INFY")
    df = process_data(df)

    print("Columns:", df.columns)
    print(df.head())

    summary = get_summary(df)
    print("\nSummary:", summary)