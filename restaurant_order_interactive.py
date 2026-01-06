#!/usr/bin/env python3
"""
Interactive Restaurant Food Ordering System
User can manually input orders through command-line interface
"""

class Restaurant:
    def __init__(self, name):
        self.name = name
        self.menu = {
            "Burger": 8.99,
            "Pizza": 12.99,
            "Pasta": 10.99,
            "Salad": 6.99,
            "Fries": 3.99,
            "Soda": 1.99,
            "Coffee": 2.99,
            "Ice Cream": 4.99
        }
        self.order = []

    def display_menu(self):
        """Display the restaurant menu"""
        print(f"\n{'='*40}")
        print(f"  Welcome to {self.name}!")
        print(f"{'='*40}")
        print("\nMENU:")
        print("-" * 40)
        for i, (item, price) in enumerate(self.menu.items(), 1):
            print(f"{i}. {item:<20} ${price:>6.2f}")
        print("-" * 40)

    def add_to_order(self, item_name, quantity=1):
        """Add item to order"""
        if item_name in self.menu:
            self.order.append({
                "item": item_name,
                "price": self.menu[item_name],
                "quantity": quantity
            })
            print(f"✓ Added {quantity}x {item_name} to order")
            return True
        else:
            print(f"✗ Sorry, '{item_name}' is not on the menu")
            return False

    def remove_from_order(self, item_name):
        """Remove item from order"""
        for i, order_item in enumerate(self.order):
            if order_item["item"] == item_name:
                self.order.pop(i)
                print(f"✓ Removed {item_name} from order")
                return True
        print(f"✗ '{item_name}' not found in order")
        return False

    def calculate_total(self):
        """Calculate order total"""
        total = sum(item["price"] * item["quantity"] for item in self.order)
        return total

    def display_order(self):
        """Display current order summary"""
        if not self.order:
            print("\nYour order is empty!")
            return

        print(f"\n{'='*40}")
        print("  YOUR ORDER")
        print(f"{'='*40}")
        for item in self.order:
            subtotal = item["price"] * item["quantity"]
            print(f"{item['quantity']}x {item['item']:<15} ${item['price']:>6.2f}  =  ${subtotal:>6.2f}")

        tax = self.calculate_total() * 0.08  # 8% tax
        total = self.calculate_total() + tax

        print("-" * 40)
        print(f"{'Subtotal:':<25} ${self.calculate_total():>6.2f}")
        print(f"{'Tax (8%):':<25} ${tax:>6.2f}")
        print(f"{'TOTAL:':<25} ${total:>6.2f}")
        print("=" * 40)

    def place_order(self):
        """Finalize and place the order"""
        if not self.order:
            print("\nCannot place empty order!")
            return False

        self.display_order()
        print("\n✓ Order placed successfully!")
        print("Thank you for your order. It will be ready soon!")
        return True

    def get_menu_items(self):
        """Return list of menu items"""
        return list(self.menu.keys())


def main():
    """Main interactive function"""
    restaurant = Restaurant("The Hungry Coder")

    while True:
        print("\n" + "="*40)
        print("  MAIN MENU")
        print("="*40)
        print("1. View Menu")
        print("2. Add Item to Order")
        print("3. Remove Item from Order")
        print("4. View Current Order")
        print("5. Place Order & Checkout")
        print("6. Exit")
        print("-"*40)

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            restaurant.display_menu()

        elif choice == "2":
            restaurant.display_menu()
            item_name = input("\nEnter item name: ").strip()

            # Match item case-insensitively
            matched_item = None
            for menu_item in restaurant.get_menu_items():
                if menu_item.lower() == item_name.lower():
                    matched_item = menu_item
                    break

            if matched_item:
                try:
                    quantity = int(input("Enter quantity: ").strip())
                    if quantity > 0:
                        restaurant.add_to_order(matched_item, quantity)
                    else:
                        print("✗ Quantity must be positive!")
                except ValueError:
                    print("✗ Invalid quantity!")
            else:
                print(f"✗ '{item_name}' not found on menu")

        elif choice == "3":
            if not restaurant.order:
                print("\nYour order is empty!")
            else:
                restaurant.display_order()
                item_name = input("\nEnter item name to remove: ").strip()

                # Match item case-insensitively
                matched_item = None
                for order_item in restaurant.order:
                    if order_item["item"].lower() == item_name.lower():
                        matched_item = order_item["item"]
                        break

                if matched_item:
                    restaurant.remove_from_order(matched_item)
                else:
                    print(f"✗ '{item_name}' not found in order")

        elif choice == "4":
            restaurant.display_order()

        elif choice == "5":
            if restaurant.place_order():
                restaurant.order = []  # Clear order after placing
                input("\nPress Enter to start a new order...")

        elif choice == "6":
            print("\nThank you for visiting! Goodbye!")
            break

        else:
            print("\n✗ Invalid choice! Please enter 1-6")


if __name__ == "__main__":
    main()
