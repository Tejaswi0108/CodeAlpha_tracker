
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130
}
portfolio = {}
num_stocks = int(input("How many stocks do you want to enter? "))

for _ in range(num_stocks):
    stock = input("Enter stock symbol (e.g., AAPL): ").upper()
    quantity = int(input(f"Enter quantity of {stock}: "))
    portfolio[stock] = quantity
total_value = 0

for stock, quantity in portfolio.items():
    if stock in stock_prices:
        value = stock_prices[stock] * quantity
        total_value += value
    else:
        print(f"Price for {stock} not found. Skipping.")
print(f"\nTotal Investment Value: ${total_value}")
with open("portfolio_summary.txt", "w") as file:
    file.write(f"Total Investment Value: ${total_value}\n")
import csv

with open("portfolio_summary.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Stock", "Quantity", "Price", "Value"])
    for stock, quantity in portfolio.items():
        if stock in stock_prices:
            price = stock_prices[stock]
            value = price * quantity
            writer.writerow([stock, quantity, price, value])
    writer.writerow(["Total", "", "", total_value])
