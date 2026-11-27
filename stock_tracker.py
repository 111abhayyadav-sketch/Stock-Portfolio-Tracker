
# Stock Portfolio Tracker

import csv

# Stock prices dictionary
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 170,
    "MSFT": 420,
    "AMZN": 200
}

portfolio = []

print("===== STOCK PORTFOLIO TRACKER =====")

while True:

    stock = input("\nEnter stock symbol: ").upper()

    if stock not in stock_prices:
        print("Stock not found! Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be positive.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    price = stock_prices[stock]

    total = price * quantity

    portfolio.append({
        "Stock": stock,
        "Price": price,
        "Quantity": quantity,
        "Total": total
    })

    print("Stock:", stock)
    print("Price:", price)
    print("Quantity:", quantity)
    print("Investment:", total)

    choice = input("\nAdd another stock? (yes/no): ").lower()

    if choice != "yes":
        break

# Calculate total investment
grand_total = sum(item["Total"] for item in portfolio)

print("\n===== YOUR PORTFOLIO =====")

for item in portfolio:
    print(item)

print("\nTotal Investment:", grand_total)

# Save result in CSV file
save = input("\nSave portfolio in CSV? (yes/no): ").lower()

if save == "yes":

    with open("portfolio.csv", "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["Stock", "Price", "Quantity", "Total"]
        )

        writer.writeheader()
        writer.writerows(portfolio)

    print("Portfolio saved successfully!")

print("\nThank you for using Stock Portfolio Tracker!")
