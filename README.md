# Restaurant Food Ordering System

A complete restaurant ordering system with three different interfaces: CLI (automated), Interactive CLI, GUI (Tkinter), and Web (Flask).

## 🍔 Features

- View menu with prices
- Add items to order with quantities
- Remove items from order
- Calculate subtotal, tax (8%), and total
- Place orders

## 📦 Files

1. **restaurant_order.py** - Automated CLI demo version
2. **restaurant_order_interactive.py** - Interactive command-line interface
3. **restaurant_order_gui.py** - GUI version using Tkinter
4. **restaurant_order_web.py** - Web interface using Flask

## 🚀 How to Run in PyCharm

### 1. Automated CLI Version
```bash
python restaurant_order.py
```
Runs a demonstration of the ordering system with pre-defined orders.

### 2. Interactive CLI Version
```bash
python restaurant_order_interactive.py
```
Interactive menu where you can:
- View menu
- Add items manually
- Remove items
- View current order
- Place order and checkout

### 3. GUI Version (Tkinter)
```bash
python restaurant_order_gui.py
```
Opens a graphical window with:
- Visual menu with prices
- Quantity selectors
- Add to order buttons
- Order summary panel
- Clear and place order buttons

**Requirements:** Python with tkinter (usually included)

### 4. Web Version (Flask)
```bash
# First, install Flask
pip install -r requirements.txt

# Then run the server
python restaurant_order_web.py
```
Opens a web server at `http://localhost:5000` with:
- Modern, responsive design
- Real-time order updates
- Mobile-friendly interface

**Requirements:** Flask (install via requirements.txt)

## 📋 Menu Items

| Item | Price |
|------|-------|
| Burger | $8.99 |
| Pizza | $12.99 |
| Pasta | $10.99 |
| Salad | $6.99 |
| Fries | $3.99 |
| Soda | $1.99 |
| Coffee | $2.99 |
| Ice Cream | $4.99 |

## 🎯 Testing in PyCharm

1. **Right-click** any Python file
2. Select **"Run 'filename'"** or press `Shift + F10`
3. View output in the PyCharm Run console

For the GUI version, a window will pop up.
For the web version, open your browser to http://localhost:5000.

## 💡 Customization

All versions use the same menu structure. To modify:
- Edit the `menu` dictionary with your items and prices
- Adjust the tax rate (currently 8%)
- Customize UI colors and styles

## 📝 Notes

- Tax rate is set to 8%
- All prices are in USD
- Quantities can be 1-10 items
- Orders are calculated in real-time

Enjoy ordering! 🍕🍔🍟
