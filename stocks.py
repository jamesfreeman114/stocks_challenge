ticker_symbols = {
    "GM": "General Motors",
    "CAT": "Caterpillar",
    "EK": "Eastman Kodak",
    "GE": "General Electric",
}


# Make a list of tuples. The list represents the collection of all stock purchases by an important client. Each tuple in the list represents a single purchase.

purchase_list = [
    ("GE", 100, "10-sep-2001", 48),
    ("CAT", 100, "1-apr-1999", 24),
    ("GE", 200, "1-jul-1998", 56),
    ("EK", 100, "15-jan-2005", 75),
    ("CAT", 50, "20-jul-2009", 90),
    ("GM", 100, "16-apr-2010", 100),
    ("EK", 150, "1-may-2010", 115),
    ("GE", 125, "14-aug-2012", 140),
    ("CAT", 150, "1-sep-2012", 80),
    ("GM", 100, "12-dec-2012", 90),
]

# Create a purchase history report that computes the full purchase price (shares times dollars) for each stock purchase and uses the ticker_symbols dictionary to look up the full company name.

print("List of all purchases")
print("---------------------")

for purchase in purchase_list:
    ticker, shares, date, price_per_share = purchase
    company_name = ticker_symbols[ticker]
    total_price = shares * price_per_share

    print(f"{company_name} stock purchased for ${total_price}")

# Create a second purchase summary that accumulates total investment by ticker symbol. In the above sample data, there are two purchases of GE. Create a dictionary where, for each company, the ticker symbol is the key, and the value is a list of all purchases of that company's stock.

purchases_by_ticker = {}

print("Purchases by Ticker")
print("-------------------")


for purchase in purchase_list:
    ticker, shares, date, price_per_share = purchase

    # If ticker not in dictionary yet, create a new list for it
    if ticker not in purchases_by_ticker:
        purchases_by_ticker[ticker] = []

    # Add this purchase to the ticker's list
    purchases_by_ticker[ticker].append(purchase)

portfolio_total = 0

for ticker, purchases in purchases_by_ticker.items():
    company_name = ticker_symbols[ticker]
    
    # Calculate total investment for this ticker
    total_investment = 0
    
    for purchase in purchases:
        shares = purchase[1]
        price_per_share = purchase[3]
        total_investment += shares * price_per_share
        portfolio_total += total_investment
    
    print(f"{company_name}: ${total_investment}")

print()   
print("Portfolio Total")
print("---------------")
print(f"${portfolio_total}")
