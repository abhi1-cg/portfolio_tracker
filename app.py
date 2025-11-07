import yfinance as yf
import pandas as pd
import time

def get_stock_data(tickers):
    """
    Fetch live data for multiple tickers using Yahoo Finance.
    """
    data = yf.download(tickers=tickers, period="1d", interval="1m")
    last_row = data['Close'].iloc[-1]
    prev_row = data['Close'].iloc[-2]

    result = []
    for ticker in tickers:
        current_price = last_row[ticker]
        prev_price = prev_row[ticker]
        change = current_price - prev_price
        percent_change = (change / prev_price) * 100
        result.append([ticker, round(current_price, 2), round(change, 2), round(percent_change, 2)])
    return pd.DataFrame(result, columns=["Symbol", "Current Price", "Change ($)", "Change (%)"])

def main():
    print("\n Welcome to the Dynamic Stock Tracker!\n")
    print("Enter stock tickers separated by commas (e.g., AAPL, TSLA, MSFT, NVDA)")
    print("Type 'exit' anytime to quit.\n")

    while True:
        user_input = input("Enter stock symbols: ").strip()
        if user_input.lower() == "exit":
            print("Exiting program. Goodbye!")
            break

        tickers = [s.strip().upper() for s in user_input.split(",") if s.strip()]
        if not tickers:
            print("Please enter at least one valid ticker symbol.\n")
            continue

        try:
            print("\nFetching live data... please wait ")
            df = get_stock_data(tickers)
            print("\nStock Performance:\n")
            print(df.to_string(index=False))

            print("\n🔁 Would you like to refresh this data periodically?")
            refresh_choice = input("Type 'y' to refresh every 30s, or press Enter to skip: ").lower()
            if refresh_choice == "y":
                print("\nPress Ctrl + C to stop refreshing.\n")
                while True:
                    df = get_stock_data(tickers)
                    print(df.to_string(index=False))
                    time.sleep(30)
                    print("\nRefreshing...\n")

        except Exception as e:
            print(f"\nError fetching data: {e}")
        print("\n--------------------------------------------\n")

if __name__ == "__main__":
    main()
