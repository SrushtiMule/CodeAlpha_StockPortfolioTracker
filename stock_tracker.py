
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 135
}

print("📈 Stock Portfolio Tracker")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

stock_name = input("\nEnter Stock Name: ").upper()

if stock_name in stock_prices:

    quantity = int(input("Enter Quantity of Shares: "))

    price = stock_prices[stock_name]
    total_investment = price * quantity

    print("\n✅ Investment Summary")
    print(f"Stock Name       : {stock_name}")
    print(f"Price per Share  : ${price}")
    print(f"Quantity Bought  : {quantity}")
    print(f"Total Investment : ${total_investment}")

    save = input("\nDo you want to save this result in a file? (yes/no): ").lower()

    if save == "yes":
        with open("portfolio.txt", "a") as file:
            file.write(f"Stock: {stock_name}, Quantity: {quantity}, Total: ${total_investment}\n")

        print("✅ Saved Successfully in portfolio.txt")

else:
    print("❌ Stock not found!")

print("\nThank you 🚀")
