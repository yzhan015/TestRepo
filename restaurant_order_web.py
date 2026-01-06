#!/usr/bin/env python3
"""
Web-based Restaurant Food Ordering System using Flask
Run this file and visit http://localhost:5000 in your browser
"""

from flask import Flask, render_template_string, request, jsonify, session
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Menu items
MENU = {
    "Burger": 8.99,
    "Pizza": 12.99,
    "Pasta": 10.99,
    "Salad": 6.99,
    "Fries": 3.99,
    "Soda": 1.99,
    "Coffee": 2.99,
    "Ice Cream": 4.99
}

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Hungry Coder - Restaurant</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
        }

        header {
            background: white;
            padding: 30px;
            border-radius: 15px;
            text-align: center;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            margin-bottom: 30px;
        }

        h1 {
            color: #333;
            font-size: 2.5em;
            margin-bottom: 10px;
        }

        .subtitle {
            color: #666;
            font-size: 1.2em;
        }

        .main-content {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
        }

        .menu-section, .order-section {
            background: white;
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }

        h2 {
            color: #667eea;
            margin-bottom: 20px;
            font-size: 1.8em;
            border-bottom: 3px solid #667eea;
            padding-bottom: 10px;
        }

        .menu-item {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 15px;
            margin: 10px 0;
            background: #f8f9fa;
            border-radius: 10px;
            transition: all 0.3s;
        }

        .menu-item:hover {
            background: #e9ecef;
            transform: translateX(5px);
        }

        .item-info {
            flex: 1;
        }

        .item-name {
            font-weight: bold;
            font-size: 1.1em;
            color: #333;
        }

        .item-price {
            color: #27ae60;
            font-weight: bold;
            font-size: 1.2em;
            margin: 0 15px;
        }

        .item-controls {
            display: flex;
            align-items: center;
            gap: 10px;
        }

        input[type="number"] {
            width: 60px;
            padding: 8px;
            border: 2px solid #ddd;
            border-radius: 5px;
            font-size: 1em;
            text-align: center;
        }

        button {
            padding: 10px 20px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-weight: bold;
            transition: all 0.3s;
            font-size: 0.9em;
        }

        .add-btn {
            background: #667eea;
            color: white;
        }

        .add-btn:hover {
            background: #5568d3;
            transform: scale(1.05);
        }

        .clear-btn {
            background: #e74c3c;
            color: white;
            width: 100%;
            margin-top: 10px;
        }

        .clear-btn:hover {
            background: #c0392b;
        }

        .checkout-btn {
            background: #27ae60;
            color: white;
            width: 100%;
            padding: 15px;
            font-size: 1.2em;
            margin-top: 15px;
        }

        .checkout-btn:hover {
            background: #229954;
            transform: scale(1.02);
        }

        .order-list {
            background: #f8f9fa;
            padding: 15px;
            border-radius: 10px;
            min-height: 200px;
            margin-bottom: 15px;
        }

        .order-item {
            display: flex;
            justify-content: space-between;
            padding: 10px;
            margin: 5px 0;
            background: white;
            border-radius: 5px;
            border-left: 4px solid #667eea;
        }

        .order-empty {
            text-align: center;
            color: #999;
            padding: 50px 20px;
            font-style: italic;
        }

        .order-summary {
            border-top: 2px solid #ddd;
            padding-top: 15px;
            margin-top: 15px;
        }

        .summary-line {
            display: flex;
            justify-content: space-between;
            padding: 8px 0;
            font-size: 1.1em;
        }

        .summary-line.total {
            font-size: 1.3em;
            font-weight: bold;
            color: #667eea;
            border-top: 2px solid #667eea;
            padding-top: 15px;
            margin-top: 10px;
        }

        .success-message {
            background: #d4edda;
            color: #155724;
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 15px;
            border: 1px solid #c3e6cb;
            display: none;
        }

        @media (max-width: 768px) {
            .main-content {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🍔 The Hungry Coder 🍕</h1>
            <p class="subtitle">Delicious food, delivered fresh!</p>
        </header>

        <div class="main-content">
            <div class="menu-section">
                <h2>Menu</h2>
                {% for item, price in menu.items() %}
                <div class="menu-item">
                    <div class="item-info">
                        <div class="item-name">{{ item }}</div>
                    </div>
                    <div class="item-price">${{ "%.2f"|format(price) }}</div>
                    <div class="item-controls">
                        <input type="number" id="qty-{{ item }}" value="1" min="1" max="10">
                        <button class="add-btn" onclick="addToOrder('{{ item }}', {{ price }})">Add</button>
                    </div>
                </div>
                {% endfor %}
            </div>

            <div class="order-section">
                <h2>Your Order</h2>
                <div id="success-msg" class="success-message">
                    ✓ Order placed successfully! Thank you!
                </div>
                <div id="order-list" class="order-list">
                    <div class="order-empty">No items in your order yet.<br>Add items from the menu!</div>
                </div>
                <button class="clear-btn" onclick="clearOrder()">Clear Order</button>
                <button class="checkout-btn" onclick="placeOrder()">Place Order</button>
            </div>
        </div>
    </div>

    <script>
        let order = [];

        function addToOrder(item, price) {
            const qtyInput = document.getElementById('qty-' + item);
            const quantity = parseInt(qtyInput.value);

            if (quantity > 0) {
                order.push({
                    item: item,
                    price: price,
                    quantity: quantity
                });
                updateOrderDisplay();
                qtyInput.value = 1;
            }
        }

        function clearOrder() {
            if (order.length > 0 && confirm('Clear your entire order?')) {
                order = [];
                updateOrderDisplay();
            }
        }

        function updateOrderDisplay() {
            const orderList = document.getElementById('order-list');
            document.getElementById('success-msg').style.display = 'none';

            if (order.length === 0) {
                orderList.innerHTML = '<div class="order-empty">No items in your order yet.<br>Add items from the menu!</div>';
                return;
            }

            let html = '';
            let subtotal = 0;

            order.forEach((item, index) => {
                const itemTotal = item.price * item.quantity;
                subtotal += itemTotal;
                html += `
                    <div class="order-item">
                        <span>${item.quantity}x ${item.item}</span>
                        <span>$${itemTotal.toFixed(2)}</span>
                    </div>
                `;
            });

            const tax = subtotal * 0.08;
            const total = subtotal + tax;

            html += `
                <div class="order-summary">
                    <div class="summary-line">
                        <span>Subtotal:</span>
                        <span>$${subtotal.toFixed(2)}</span>
                    </div>
                    <div class="summary-line">
                        <span>Tax (8%):</span>
                        <span>$${tax.toFixed(2)}</span>
                    </div>
                    <div class="summary-line total">
                        <span>TOTAL:</span>
                        <span>$${total.toFixed(2)}</span>
                    </div>
                </div>
            `;

            orderList.innerHTML = html;
        }

        function placeOrder() {
            if (order.length === 0) {
                alert('Please add items to your order first!');
                return;
            }

            const subtotal = order.reduce((sum, item) => sum + (item.price * item.quantity), 0);
            const total = subtotal + (subtotal * 0.08);

            if (confirm(`Place order for $${total.toFixed(2)}?`)) {
                document.getElementById('success-msg').style.display = 'block';
                order = [];
                updateOrderDisplay();

                setTimeout(() => {
                    document.getElementById('success-msg').style.display = 'none';
                }, 5000);
            }
        }
    </script>
</body>
</html>
"""


@app.route('/')
def index():
    """Main page"""
    return render_template_string(HTML_TEMPLATE, menu=MENU)


if __name__ == '__main__':
    print("\n" + "="*50)
    print("  Restaurant Ordering System - Web Interface")
    print("="*50)
    print("\n✓ Server starting...")
    print("✓ Open your browser and visit: http://localhost:5000")
    print("✓ Press Ctrl+C to stop the server\n")
    print("="*50 + "\n")

    app.run(debug=True, host='0.0.0.0', port=5000)
