#!/usr/bin/env python3
"""
Simple Restaurant Food Ordering System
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
        for item, price in self.menu.items():
            print(f"{item:<20} ${price:>6.2f}")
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


def main():
    """Main function to run the ordering system"""
    restaurant = Restaurant("The Hungry Coder")

    # Display menu
    restaurant.display_menu()

    # Example order flow
    print("\n--- ORDERING ---")
    restaurant.add_to_order("Burger", 2)
    restaurant.add_to_order("Fries", 2)
    restaurant.add_to_order("Pizza", 1)
    restaurant.add_to_order("Soda", 3)
    restaurant.add_to_order("Ice Cream", 1)

    # Display current order
    restaurant.display_order()

    # Remove an item
    print("\n--- MODIFICATIONS ---")
    restaurant.remove_from_order("Pizza")

    # Display updated order
    restaurant.display_order()

    # Place order
    print("\n--- CHECKOUT ---")
    restaurant.place_order()


if __name__ == "__main__":
    main()
