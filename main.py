# ==========================================
# CodeAlpha Internship - Task 2
# Project Name: Stock Portfolio Tracker
# ==========================================

# 1. Hardcoded Stock Prices (Dictionary)
STOCK_PRICES = {
    "AAPL": 180.0,  # Apple Inc.
    "TSLA": 250.0,  # Tesla Inc.
    "GOOGL": 150.0,  # Google Alphabet
    "MSFT": 400.0,  # Microsoft
    "AMZN": 175.0  # Amazon
}


def display_available_stocks():
    print("\n--- Available Stocks and Prices ---")
    for stock, price in STOCK_PRICES.items():
        print(f"  - {stock}: ${price:.2f}")
    print("-----------------------------------\n")


def main():
    print("========================================")
    print("   WELCOME TO STOCK PORTFOLIO TRACKER   ")
    print("========================================")

    display_available_stocks()

    portfolio = []
    total_investment = 0.0

    while True:
        stock_name = input("Enter stock symbol (e.g., AAPL, TSLA) or 'done' to finish: ").strip().upper()

        if stock_name == 'DONE':
            break

        if stock_name not in STOCK_PRICES:
            print("❌ Invalid stock symbol or not in predefined list. Please try again.\n")
            continue

        try:
            quantity = int(input(f"Enter quantity for {stock_name}: "))
            if quantity <= 0:
                print("❌ Quantity must be greater than zero.\n")
                continue
        except ValueError:
            print("❌ Invalid input! Please enter a valid integer quantity.\n")
            continue

        price = STOCK_PRICES[stock_name]
        total_cost = price * quantity
        total_investment += total_cost

        portfolio.append({
            "stock": stock_name,
            "price": price,
            "quantity": quantity,
            "total_cost": total_cost
        })

        print(f"✅ Added {quantity} share(s) of {stock_name} @ ${price:.2f} each. (Subtotal: ${total_cost:.2f})\n")

    # Display Summary
    print("\n========================================")
    print("           PORTFOLIO SUMMARY            ")
    print("========================================")

    if not portfolio:
        print("No stocks added to the portfolio.")
        return

    print(f"{'Stock':<10} {'Price ($)':<12} {'Quantity':<10} {'Total Cost ($)':<12}")
    print("-" * 48)
    for item in portfolio:
        print(f"{item['stock']:<10} ${item['price']:<11.2f} {item['quantity']:<10} ${item['total_cost']:<11.2f}")

    print("-" * 48)
    print(f"TOTAL INVESTMENT VALUE: ${total_investment:.2f}")
    print("========================================\n")

    # Save to File (.txt)
    file_option = input("Do you want to save this summary to a file? (yes/no): ").strip().lower()
    if file_option in ['yes', 'y']:
        filename = "portfolio_summary.txt"
        with open(filename, "w") as file:
            file.write("========================================\n")
            file.write("           PORTFOLIO SUMMARY            \n")
            file.write("========================================\n")
            file.write(f"{'Stock':<10} {'Price ($)':<12} {'Quantity':<10} {'Total Cost ($)':<12}\n")
            file.write("-" * 48 + "\n")
            for item in portfolio:
                file.write(
                    f"{item['stock']:<10} ${item['price']:<11.2f} {item['quantity']:<10} ${item['total_cost']:<11.2f}\n")
            file.write("-" * 48 + "\n")
            file.write(f"TOTAL INVESTMENT VALUE: ${total_investment:.2f}\n")
            file.write("========================================\n")
        print(f"✅ Portfolio summary saved successfully to '{filename}'!")


if __name__ == "__main__":
    main()