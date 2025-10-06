class StockPortfolioTracker:
    def __init__(self, stock_prices):
        self.stock_prices = stock_prices

    def calculate_total_price(self, user_portfolio):
        total = 0
        for stock_name, quantity in user_portfolio.items():
            total += self.stock_prices.get(stock_name, 0) * quantity
        return total

    def print_portfolio(self, user_portfolio):
        print("\n--- Your Portfolio ---")
        for stock_name, quantity in user_portfolio.items():
            stock_value = self.stock_prices.get(stock_name, 0) * quantity
            print(f"{stock_name.title()}: {quantity} shares X ${self.stock_prices.get(stock_name, 0)} = ${stock_value}")
        total = self.calculate_total_price(user_portfolio)
        print(f"\nYour total investment value is: ${total}")
        self.storing_data(user_portfolio, total)

    def storing_data(self, user_portfolio, total):
        """Append each investment to file including total investment."""
        try:
            with open("total_investment.txt", "a") as f:
                f.write("\n--- New Investment Session ---\n")
                for stock_name, quantity in user_portfolio.items():
                    stock_value = self.stock_prices.get(stock_name, 0) * quantity
                    f.write(f"{stock_name.title()}: {quantity} shares X ${self.stock_prices.get(stock_name, 0)} = ${stock_value}\n")
                f.write(f"Total investment in this session: ${total}\n")
            print("Investment data appended to 'total_investment.txt'")
        except Exception as e:
            print(f"Error storing data: {e}")


def main():
    stock_prices = {"apple": 120, "tesla": 230, "google": 240, "tcs": 189, "microsoft": 320}
    user_portfolio = {}

    while True:
        try:
            stock_name = input("Enter stock name: ").lower()
            if stock_name in stock_prices:
                quantity_input = input("Enter number of shares: ")
                if not quantity_input.isdigit() or int(quantity_input) < 0:
                    print("Invalid input! Quantity must be a non-negative number.")
                    continue
                quantity = int(quantity_input)

                if stock_name in user_portfolio:
                    user_portfolio[stock_name] += quantity
                else:
                    user_portfolio[stock_name] = quantity
            else:
                print(f"{stock_name.title()} is not in the available stocks list: {list(stock_prices.keys())}")

            # Strict yes/no input for continuing
            while True:
                another = input("\nDo you want to enter another stock? (yes/no): ").strip().lower()
                if another in ('yes', 'no'):
                    break
                print("Invalid input! Please type 'yes' or 'no'.")

            if another == 'no':
                break

        except KeyboardInterrupt:
            print("\nInput interrupted by user. Exiting...")
            return
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    if user_portfolio:
        tracker = StockPortfolioTracker(stock_prices)
        tracker.print_portfolio(user_portfolio)
    else:
        print("You did not enter any stocks. Thank you!")


if __name__ == "__main__":
    main()
