#!/usr/bin/env python3
"""
GUI Restaurant Food Ordering System using Tkinter
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext


class RestaurantGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("The Hungry Coder - Restaurant Ordering System")
        self.root.geometry("800x600")
        self.root.configure(bg="#f0f0f0")

        # Menu items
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

        # Order list
        self.order = []

        # Create UI
        self.create_widgets()

    def create_widgets(self):
        """Create all UI components"""
        # Title
        title_frame = tk.Frame(self.root, bg="#2c3e50", height=60)
        title_frame.pack(fill=tk.X)
        title_label = tk.Label(
            title_frame,
            text="🍔 The Hungry Coder Restaurant 🍕",
            font=("Arial", 20, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title_label.pack(pady=15)

        # Main container
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Left panel - Menu
        left_frame = tk.LabelFrame(
            main_frame,
            text="Menu",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=10,
            pady=10
        )
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))

        # Menu items with buttons
        for item, price in self.menu.items():
            item_frame = tk.Frame(left_frame, bg="white")
            item_frame.pack(fill=tk.X, pady=5)

            item_label = tk.Label(
                item_frame,
                text=f"{item}",
                font=("Arial", 11),
                bg="white",
                width=15,
                anchor="w"
            )
            item_label.pack(side=tk.LEFT)

            price_label = tk.Label(
                item_frame,
                text=f"${price:.2f}",
                font=("Arial", 11, "bold"),
                bg="white",
                fg="#27ae60",
                width=8
            )
            price_label.pack(side=tk.LEFT)

            # Quantity spinbox
            qty_spinbox = tk.Spinbox(
                item_frame,
                from_=1,
                to=10,
                width=5,
                font=("Arial", 10)
            )
            qty_spinbox.pack(side=tk.LEFT, padx=5)

            # Add button
            add_btn = tk.Button(
                item_frame,
                text="Add",
                command=lambda i=item, q=qty_spinbox: self.add_to_order(i, q),
                bg="#3498db",
                fg="white",
                font=("Arial", 9, "bold"),
                cursor="hand2",
                width=6
            )
            add_btn.pack(side=tk.LEFT)

        # Right panel - Order
        right_frame = tk.LabelFrame(
            main_frame,
            text="Current Order",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=10,
            pady=10
        )
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))

        # Order display
        self.order_text = scrolledtext.ScrolledText(
            right_frame,
            height=15,
            font=("Courier", 10),
            bg="#ecf0f1",
            state=tk.DISABLED
        )
        self.order_text.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        # Buttons frame
        btn_frame = tk.Frame(right_frame, bg="white")
        btn_frame.pack(fill=tk.X)

        clear_btn = tk.Button(
            btn_frame,
            text="Clear Order",
            command=self.clear_order,
            bg="#e74c3c",
            fg="white",
            font=("Arial", 10, "bold"),
            cursor="hand2",
            padx=10,
            pady=5
        )
        clear_btn.pack(side=tk.LEFT, padx=5)

        remove_btn = tk.Button(
            btn_frame,
            text="Remove Last Item",
            command=self.remove_last_item,
            bg="#f39c12",
            fg="white",
            font=("Arial", 10, "bold"),
            cursor="hand2",
            padx=10,
            pady=5
        )
        remove_btn.pack(side=tk.LEFT, padx=5)

        # Bottom frame - Total and Checkout
        bottom_frame = tk.Frame(self.root, bg="#ecf0f1", height=80)
        bottom_frame.pack(fill=tk.X, padx=10, pady=(0, 10))

        self.total_label = tk.Label(
            bottom_frame,
            text="Total: $0.00",
            font=("Arial", 16, "bold"),
            bg="#ecf0f1",
            fg="#2c3e50"
        )
        self.total_label.pack(side=tk.LEFT, padx=20, pady=15)

        checkout_btn = tk.Button(
            bottom_frame,
            text="Place Order",
            command=self.place_order,
            bg="#27ae60",
            fg="white",
            font=("Arial", 14, "bold"),
            cursor="hand2",
            padx=30,
            pady=10
        )
        checkout_btn.pack(side=tk.RIGHT, padx=20, pady=15)

    def add_to_order(self, item, qty_widget):
        """Add item to order"""
        try:
            quantity = int(qty_widget.get())
            if quantity > 0:
                self.order.append({
                    "item": item,
                    "price": self.menu[item],
                    "quantity": quantity
                })
                self.update_order_display()
            else:
                messagebox.showwarning("Invalid Quantity", "Quantity must be positive!")
        except ValueError:
            messagebox.showerror("Error", "Invalid quantity!")

    def remove_last_item(self):
        """Remove last item from order"""
        if self.order:
            removed = self.order.pop()
            self.update_order_display()
            messagebox.showinfo("Item Removed", f"Removed {removed['item']} from order")
        else:
            messagebox.showwarning("Empty Order", "No items to remove!")

    def clear_order(self):
        """Clear entire order"""
        if self.order:
            if messagebox.askyesno("Clear Order", "Are you sure you want to clear the order?"):
                self.order = []
                self.update_order_display()
        else:
            messagebox.showinfo("Empty Order", "Order is already empty!")

    def calculate_total(self):
        """Calculate order total"""
        subtotal = sum(item["price"] * item["quantity"] for item in self.order)
        tax = subtotal * 0.08
        total = subtotal + tax
        return subtotal, tax, total

    def update_order_display(self):
        """Update order display text"""
        self.order_text.config(state=tk.NORMAL)
        self.order_text.delete(1.0, tk.END)

        if not self.order:
            self.order_text.insert(tk.END, "No items in order yet.\n\nAdd items from the menu!")
            self.total_label.config(text="Total: $0.00")
        else:
            self.order_text.insert(tk.END, "="*45 + "\n")
            self.order_text.insert(tk.END, "  YOUR ORDER\n")
            self.order_text.insert(tk.END, "="*45 + "\n\n")

            for item in self.order:
                subtotal = item["price"] * item["quantity"]
                line = f"{item['quantity']}x {item['item']:<12} ${item['price']:>6.2f} = ${subtotal:>6.2f}\n"
                self.order_text.insert(tk.END, line)

            subtotal, tax, total = self.calculate_total()

            self.order_text.insert(tk.END, "\n" + "-"*45 + "\n")
            self.order_text.insert(tk.END, f"Subtotal:{' '*23}${subtotal:>6.2f}\n")
            self.order_text.insert(tk.END, f"Tax (8%):{' '*23}${tax:>6.2f}\n")
            self.order_text.insert(tk.END, f"TOTAL:{' '*26}${total:>6.2f}\n")
            self.order_text.insert(tk.END, "="*45 + "\n")

            self.total_label.config(text=f"Total: ${total:.2f}")

        self.order_text.config(state=tk.DISABLED)

    def place_order(self):
        """Place the order"""
        if not self.order:
            messagebox.showwarning("Empty Order", "Please add items to your order first!")
            return

        _, _, total = self.calculate_total()

        if messagebox.askyesno("Confirm Order", f"Place order for ${total:.2f}?"):
            messagebox.showinfo(
                "Order Placed",
                "✓ Order placed successfully!\n\nThank you for your order.\nIt will be ready soon!"
            )
            self.order = []
            self.update_order_display()


def main():
    """Main function"""
    root = tk.Tk()
    app = RestaurantGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
