ticker = input("Enter the stock ticker symbol: ")
shares = int(input("Enter the number of shares: "))
cost_per_share = float(input("Enter the cost per share: "))

amount_invested = shares * cost_per_share

print()
print("Ticker symbol:", ticker.upper())
print("Number of shares:", shares)
print(f"Cost per share: ${cost_per_share:,.2f}")
print(f"Amount invested: ${amount_invested:,.2f}")
