import random

# ---------- USER INITIALIZATION ----------
player_name = input("Enter Your Name: ")

try:
    wallet_balance = int(input("Enter the amount to deposit into your trading wallet: "))
    if wallet_balance <= 0:
        print("Wallet amount must be greater than zero.")
        exit()
except ValueError:
    print("Invalid input. Please enter a numeric value.")
    exit()

initial_wallet_balance = wallet_balance  # Used for final profit calculation

# ---------- STOCK MARKET DATA ----------
stock_market = {
    "TATA": 100,
    "SUZLON": 200,
    "OLA": 60,
}

# Portfolio stores user's investments
investment_portfolio = {}

# ---------- FUNCTION: UPDATE STOCK PRICES ----------
def update_stock_prices():
    for stock_name in stock_market:
        price_change = random.randint(-20, 20)
        updated_price = stock_market[stock_name] + price_change
        stock_market[stock_name] = max(10, updated_price)

# ---------- FUNCTION: DISPLAY PORTFOLIO ----------
def display_portfolio_summary():
    print("\n------ PORTFOLIO SUMMARY ------")

    if not investment_portfolio:
        print("No investments have been made yet.")
        return

    total_investment_amount = 0
    total_market_value = 0

    for stock_name in investment_portfolio:
        number_of_shares = investment_portfolio[stock_name]["number_of_shares"]
        average_purchase_price = investment_portfolio[stock_name]["average_purchase_price"]
        current_market_price = stock_market[stock_name]

        total_invested_value = number_of_shares * average_purchase_price
        current_total_value = number_of_shares * current_market_price
        net_profit_or_loss = current_total_value - total_invested_value
        percentage_change = (net_profit_or_loss / total_invested_value) * 100 if total_invested_value != 0 else 0

        total_investment_amount += total_invested_value
        total_market_value += current_total_value

        print(f"\nStock Name: {stock_name}")
        print(f"Number of Shares Owned: {number_of_shares}")
        print(f"Average Purchase Price: {average_purchase_price:.2f}")
        print(f"Current Market Price: {current_market_price}")
        print(f"Total Investment Value: {total_invested_value:.2f}")
        print(f"Current Market Value: {current_total_value:.2f}")
        print(f"Net Profit / Loss: {net_profit_or_loss:.2f} ({percentage_change:.2f}%)")

    overall_profit_or_loss = total_market_value - total_investment_amount
    overall_percentage = (overall_profit_or_loss / total_investment_amount) * 100 if total_investment_amount != 0 else 0

    print("\n------ OVERALL PORTFOLIO PERFORMANCE ------")
    print(f"Total Investment: {total_investment_amount:.2f}")
    print(f"Total Market Value: {total_market_value:.2f}")
    print(f"Overall Profit / Loss: {overall_profit_or_loss:.2f} ({overall_percentage:.2f}%)")

# ---------- FUNCTION: SAVE LEADERBOARD ----------
def save_leaderboard_record(player_name, final_profit):
    with open("leaderboard.txt", "a") as leaderboard_file:
        leaderboard_file.write(f"{player_name},{final_profit}\n")

# ---------- FUNCTION: DISPLAY LEADERBOARD ----------
def display_leaderboard():
    try:
        with open("leaderboard.txt", "r") as leaderboard_file:
            leaderboard_data = []

            for record in leaderboard_file:
                name, profit = record.strip().split(",")
                leaderboard_data.append((name, float(profit)))

            leaderboard_data.sort(key=lambda entry: entry[1], reverse=True)

            print("\n🏆 TOP 5 TRADERS")
            for rank, (name, profit) in enumerate(leaderboard_data[:5], 1):
                print(f"{rank}. {name} - {profit:.2f}")

    except FileNotFoundError:
        print("No leaderboard records available yet.")

# ---------- MAIN PROGRAM LOOP ----------
while True:
    print("\n========== STOCK MARKET DASHBOARD ==========")

    for stock_name, stock_price in stock_market.items():
        print(f"{stock_name} - Current Price: {stock_price}")

    print(f"\nAvailable Wallet Balance: {wallet_balance}")

    display_portfolio_summary()

    user_choice = input("\nSelect an option:\n1. Buy Shares (B)\n2. Sell Shares (S)\n3. Exit Trading (Q)\nEnter your choice: ").lower()

    # ---------- BUY SHARES ----------
    if user_choice == 'b':
        selected_stock = input("Enter the Stock Name you want to purchase: ").upper()

        if selected_stock not in stock_market:
            print("Invalid stock selection.")
            continue

        try:
            number_of_shares_to_buy = int(input("Enter the number of shares to purchase: "))
            if number_of_shares_to_buy <= 0:
                print("Number of shares must be greater than zero.")
                continue
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        total_purchase_cost = stock_market[selected_stock] * number_of_shares_to_buy

        if total_purchase_cost > wallet_balance:
            print("Insufficient wallet balance.")
        else:
            wallet_balance -= total_purchase_cost

            if selected_stock in investment_portfolio:
                existing_shares = investment_portfolio[selected_stock]["number_of_shares"]
                existing_average_price = investment_portfolio[selected_stock]["average_purchase_price"]

                updated_total_shares = existing_shares + number_of_shares_to_buy
                updated_average_price = (
                    (existing_shares * existing_average_price) +
                    (number_of_shares_to_buy * stock_market[selected_stock])
                ) / updated_total_shares

                investment_portfolio[selected_stock]["number_of_shares"] = updated_total_shares
                investment_portfolio[selected_stock]["average_purchase_price"] = updated_average_price
            else:
                investment_portfolio[selected_stock] = {
                    "number_of_shares": number_of_shares_to_buy,
                    "average_purchase_price": stock_market[selected_stock]
                }

            print(f"Successfully purchased {number_of_shares_to_buy} shares of {selected_stock}.")

    # ---------- SELL SHARES ----------
    elif user_choice == 's':
        selected_stock = input("Enter the Stock Name you want to sell: ").upper()

        if selected_stock not in investment_portfolio:
            print("You do not own shares of this stock.")
            continue

        try:
            number_of_shares_to_sell = int(input("Enter the number of shares to sell: "))
            if number_of_shares_to_sell <= 0:
                print("Number of shares must be greater than zero.")
                continue
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        if number_of_shares_to_sell > investment_portfolio[selected_stock]["number_of_shares"]:
            print("You do not own enough shares to complete this transaction.")
        else:
            total_sale_value = stock_market[selected_stock] * number_of_shares_to_sell
            wallet_balance += total_sale_value

            investment_portfolio[selected_stock]["number_of_shares"] -= number_of_shares_to_sell

            if investment_portfolio[selected_stock]["number_of_shares"] == 0:
                del investment_portfolio[selected_stock]

            print(f"Successfully sold {number_of_shares_to_sell} shares of {selected_stock}.")

    # ---------- EXIT PROGRAM ----------
    elif user_choice == 'q':
        total_assets_value = wallet_balance

        for stock_name in investment_portfolio:
            total_assets_value += (
                investment_portfolio[stock_name]["number_of_shares"] *
                stock_market[stock_name]
            )

        final_profit_or_loss = total_assets_value - initial_wallet_balance

        print("\n========== FINAL TRADING SUMMARY ==========")
        print(f"Final Wallet Balance: {wallet_balance}")
        print(f"Total Asset Value (Including Stocks): {total_assets_value}")
        print(f"Overall Profit / Loss: {final_profit_or_loss:.2f}")

        save_leaderboard_record(player_name, final_profit_or_loss)
        display_leaderboard()

        print("\nThank you for using the Stock Market Simulation System.")
        break

    else:
        print("Invalid selection. Please choose a valid option.")

    update_stock_prices()
