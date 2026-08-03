import yfinance as yf
comps =[]
for _ in range(3):
    comps.append(input("enter tickers "))
print("Connecting to Yahoo Finance...")
for sym in comps:
# Grabs the current price and the company's full name
    comp = yf.Ticker(sym)
    current_price = comp.info.get('currentPrice')
    company_name = comp.info.get('longName')
    print(f"\nSuccess! {company_name} is currently trading at {current_price}")
