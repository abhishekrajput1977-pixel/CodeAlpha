# Hardcoded stock prices (Dictionary)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2700,
    "MSFT": 300
}

# Variable to store total investment
total_investment = 0

# Ask user for number of stocks
n = int(input("Enter the number of stocks: "))

# Open a CSV file to save the portfolio
with open("portfolio.csv", "w") as file:
    file.write("Stock,Quantity,Price,Investment\n")

    # Take input for each stock
    for i in range(n):
        stock = input("\nEnter stock name (AAPL, TSLA, GOOG, MSFT): ").upper()

        if stock in stock_prices:
            quantity = int(input("Enter quantity: "))

            price = stock_prices[stock]
            investment = price * quantity

            total_investment += investment

            print(f"Price per share: ${price}")
            print(f"Investment: ${investment}")

            # Save data to CSV file
            file.write(f"{stock},{quantity},{price},{investment}\n")
        else:
            print("Stock not found!")

print("\n----------------------------")
print(f"Total Investment = ${total_investment}")
print("Portfolio saved to portfolio.csv")
print("----------------------------")