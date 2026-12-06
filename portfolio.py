
import csv

portfolio = []

print("===== STOCK PORTFOLIO TRACKER =====")

while True:
    symbol = input("\nEnter stock ticker (or DONE): ").upper()

    if symbol == "DONE":
        break

    try:
        buy_price = float(input("Enter buying price: "))
        quantity = int(input("Enter quantity: "))
        current_price = float(input("Enter current stock price: "))

        if buy_price <= 0 or quantity <= 0 or current_price <= 0:
            print("Enter positive values only!")
            continue

        investment = buy_price * quantity
        current_value = current_price * quantity
        profit_loss = current_value - investment
        percentage = (profit_loss / investment) * 100

        portfolio.append({
            "Ticker": symbol,
            "Quantity": quantity,
            "Buying Price": buy_price,
            "Current Price": current_price,
            "Investment": investment,
            "Current Value": current_value,
            "Profit/Loss": profit_loss,
            "Profit/Loss %": percentage
        })

        print("Stock added successfully!")

    except ValueError:
        print("Please enter valid numbers!")

if portfolio:
    total_investment = sum(stock["Investment"] for stock in portfolio)
    total_value = sum(stock["Current Value"] for stock in portfolio)

    print("\n===== PORTFOLIO SUMMARY =====")

    for stock in portfolio:
        print(stock["Ticker"], 
              "Profit/Loss:", round(stock["Profit/Loss"], 2),
              "Percentage:", round(stock["Profit/Loss %"], 2), "%")

    print("\nTotal Investment:", round(total_investment, 2))
    print("Current Portfolio Value:", round(total_value, 2))
    print("Total Profit/Loss:", round(total_value - total_investment, 2))

    with open("portfolio_summary.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=portfolio[0].keys())
        writer.writeheader()
        writer.writerows(portfolio)

    print("\nSaved to portfolio_summary.csv")

else:
    print("No stocks added.")
