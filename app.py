
from flask import Flask, request, redirect, url_for
import csv

app = Flask(__name__)

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

# Store portfolio details
portfolio = []


@app.route("/", methods=["GET", "POST"])
def home():

    message = ""

    if request.method == "POST":

        action = request.form.get("action")

        # Add stock to portfolio
        if action == "add":

            stock_name = request.form.get("stock", "").upper()
            quantity = request.form.get("quantity", "")

            if stock_name not in stock_prices:
                message = "Invalid stock name! Please select an available stock."

            else:
                try:
                    quantity = int(quantity)

                    if quantity <= 0:
                        message = "Quantity must be greater than zero."

                    else:
                        price = stock_prices[stock_name]
                        investment = price * quantity

                        portfolio.append({
                            "name": stock_name,
                            "quantity": quantity,
                            "price": price,
                            "total": investment
                        })

                        message = "Stock added successfully!"

                except ValueError:
                    message = "Please enter a valid quantity."

        # Save portfolio to CSV
        elif action == "save":

            if portfolio:
                with open("portfolio.csv", "w", newline="") as file:

                    writer = csv.writer(file)

                    writer.writerow([
                        "Stock Name",
                        "Quantity",
                        "Price",
                        "Total Investment"
                    ])

                    for stock in portfolio:
                        writer.writerow([
                            stock["name"],
                            stock["quantity"],
                            stock["price"],
                            stock["total"]
                        ])

                message = "Portfolio saved successfully in portfolio.csv!"

            else:
                message = "Please add stocks before saving."

        # Clear portfolio
        elif action == "clear":
            portfolio.clear()
            message = "Portfolio cleared successfully!"

    # Calculate total investment
    total_investment = sum(
        stock["total"] for stock in portfolio
    )

    # Generate stock options
    options = ""

    for name, price in stock_prices.items():
        options += f'<option value="{name}">{name} - ${price}</option>'

    # Generate portfolio rows
    rows = ""

    for stock in portfolio:
        rows += f"""
        <tr>
            <td>{stock["name"]}</td>
            <td>{stock["quantity"]}</td>
            <td>${stock["price"]}</td>
            <td>${stock["total"]}</td>
        </tr>
        """

    if not rows:
        rows = '<tr><td colspan="4">No stocks added yet.</td></tr>'

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Stock Portfolio Tracker</title>

        <style>
            body {{
                font-family: Arial;
                background: linear-gradient(135deg, #dbeafe, #ede9fe);
                padding: 30px;
                text-align: center;
            }}

            .container {{
                max-width: 750px;
                margin: auto;
                background: white;
                padding: 30px;
                border-radius: 15px;
                box-shadow: 0 5px 20px #aaa;
            }}

            h1 {{
                color: #4338ca;
            }}

            input, select {{
                padding: 12px;
                margin: 8px;
                border: 1px solid #ccc;
                border-radius: 6px;
            }}

            button {{
                padding: 12px 20px;
                margin: 8px;
                background: #4f46e5;
                color: white;
                border: none;
                border-radius: 6px;
                cursor: pointer;
            }}

            button:hover {{
                background: #3730a3;
            }}

            table {{
                width: 100%;
                border-collapse: collapse;
                margin-top: 25px;
            }}

            th, td {{
                padding: 12px;
                border: 1px solid #ddd;
            }}

            th {{
                background: #4f46e5;
                color: white;
            }}

            .total {{
                background: #dcfce7;
                padding: 18px;
                margin-top: 20px;
                border-radius: 8px;
                color: #166534;
                font-size: 22px;
                font-weight: bold;
            }}

            .message {{
                color: #4338ca;
                font-weight: bold;
            }}
        </style>
    </head>

    <body>

    <div class="container">

        <h1>📈 Stock Portfolio Tracker</h1>

        <p>Manage your stocks and calculate your total investment.</p>

        <h3>Available Stock Prices</h3>

        <p>
            AAPL: $180 |
            TSLA: $250 |
            GOOGL: $140 |
            MSFT: $420 |
            AMZN: $190
        </p>

        <h3>Add Your Stock</h3>

        <form method="POST">

            <select name="stock" required>
                <option value="">Select Stock</option>
                {options}
            </select>

            <input
                type="number"
                name="quantity"
                placeholder="Enter Quantity"
                min="1"
                required
            >

            <button type="submit" name="action" value="add">
                Add Stock
            </button>

        </form>

        <p class="message">{message}</p>

        <h2>Your Portfolio</h2>

        <table>
            <tr>
                <th>Stock</th>
                <th>Quantity</th>
                <th>Price</th>
                <th>Investment</th>
            </tr>

            {rows}

        </table>

        <div class="total">
            Total Investment: ${total_investment}
        </div>

        <form method="POST">

            <button type="submit" name="action" value="save">
                💾 Save Portfolio
            </button>

            <button type="submit" name="action" value="clear">
                🗑 Clear Portfolio
            </button>

        </form>

    </div>

    </body>
    </html>
    """

    return html


if __name__ == "__main__":
    app.run(debug=True)
