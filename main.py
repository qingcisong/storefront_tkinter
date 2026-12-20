import tkinter as tk
from tkinter import messagebox
import pickle
import os
from RetailItem import RetailItem

# === Main Window Setup ===
root = tk.Tk()
root.geometry("200x200")
root.resizable(False, False)
root.title("Storefront Project")

inventory = []
filename = "inventory_data.pkl"

def hide_window(window):
    """
        Hides the window from the screen

        Parameters:
            window (tk.Tk): the window to hide

        Returns:
        None
    """
    window.withdraw()

def save_inventory(inventory, filename="inventory_data.pkl"):
    """
        Save inventory list to the file

        Parameters:
        None

        Returns:
        None
    """
    try:
        with open(filename, "wb") as file:
            pickle.dump(inventory, file)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save inventory: {e}")

# === Owner Window ===
def window_owner():
    """
        Opens the owner window on the screen

        Parameters:
        None

        Returns:
        None
    """
    global inventory
    root.withdraw()
    owner_win = tk.Toplevel(root)
    owner_win.title("Owner Window")
    owner_win.geometry("500x500")

    # Labels
    tk.Label(owner_win, text="Product Name:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
    tk.Label(owner_win, text="Purchase Price:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
    tk.Label(owner_win, text="Selling Price:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
    tk.Label(owner_win, text="Quantity:").grid(row=3, column=0, padx=10, pady=5, sticky="e")
    tk.Label(owner_win, text="Remove Item (by name):").grid(row=4, column=0, padx=10, pady=5, sticky="e")

    # Entries
    name_entry = tk.Entry(owner_win)
    cost_entry = tk.Entry(owner_win)
    sell_entry = tk.Entry(owner_win)
    quantity_entry = tk.Entry(owner_win)
    remove_entry = tk.Entry(owner_win)

    name_entry.grid(row=0, column=1)
    cost_entry.grid(row=1, column=1)
    sell_entry.grid(row=2, column=1)
    quantity_entry.grid(row=3, column=1)
    remove_entry.grid(row=4, column=1)

    # Inventory display
    inventory_display = tk.Text(owner_win, height=12, width=55)
    inventory_display.grid(row=7, column=0, columnspan=2, padx=10, pady=10)

    # === Functions ===
    def add_item():
        """
        Add or update an item to the inventory

        Parameters:
        None

        Returns:
        None
        """
        name = name_entry.get()
        cost = cost_entry.get()
        sell = sell_entry.get()
        qty = quantity_entry.get()

        if not name or not cost or not sell or not qty:
            messagebox.showerror("Error", "All fields are required.")
            return

        try:
            cost = float(cost)
            sell = float(sell)
            qty = int(qty)

            found = False
            for item in inventory:
                if item.product.lower() == name.lower():
                    item.expense = cost
                    item.sale_price = sell
                    item.units = qty
                    found = True
                    messagebox.showinfo(
                        "Updated Item",
                        f"Product: {item.product}\n"
                        f"Expense: ${item.expense:.2f}\n"
                        f"Sale Price: ${item.sale_price:.2f}\n"
                        f"Quantity: {item.units}"
                    )
                    break

            if not found:
                item = RetailItem(name, cost, sell, qty)
                inventory.append(item)
                messagebox.showinfo(
                    "Added Item",
                    f"Product: {item.product}\n"
                    f"Expense: ${item.expense:.2f}\n"
                    f"Sale Price: ${item.sale_price:.2f}\n"
                    f"Quantity: {item.units}"
                )

            display_inventory()
            name_entry.delete(0, tk.END)
            cost_entry.delete(0, tk.END)
            sell_entry.delete(0, tk.END)
            quantity_entry.delete(0, tk.END)
            save_inventory(inventory)

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers.")

    def display_inventory():
        """
                Show the inventory list in text box

                Parameters:
                None

                Returns:
                None
            """
        inventory_display.delete("1.0", tk.END)
        for item in inventory:
            inventory_display.insert(tk.END, str(item) + "\n")

    def load_inventory():
        """
                Load the inventory from the file

                Parameters:
                None

                Returns:
                None
            """
        global inventory
        if os.path.exists(filename):
            try:
                with open(filename, "rb") as file:
                    inventory = pickle.load(file)
                display_inventory()
                messagebox.showinfo("Loaded", "Inventory loaded successfully.")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load inventory: {e}")
        else:
            messagebox.showwarning("No File", "No saved inventory file found.")

    def remove_item():
        """
                Delete an item from the inventory by name

                Parameters:
                None

                Returns:
                None
            """
        name_to_remove = remove_entry.get().strip().lower()
        if not name_to_remove:
            messagebox.showerror("Error", "Please enter a product name to remove.")
            return

        global inventory
        for i, item in enumerate(inventory):
            if item.product.lower() == name_to_remove:
                del inventory[i]
                display_inventory()
                save_inventory(inventory)
                messagebox.showinfo("Success", f"Item '{item.product}' removed.")
                return

        messagebox.showwarning("Not Found", f"No item named '{name_to_remove}' found.")

    def print_report():
        """
                Show revenue and profit in the messagebox

                Parameters:
                None

                Returns:
                None
            """
        if not inventory:
            messagebox.showwarning("Empty Inventory", "There are no items to report.")
            return

        report_lines = []
        total_revenue = 0
        total_profit = 0

        for item in inventory:
            item_revenue = item.sale_price * item.units
            item_profit = (item.sale_price - item.expense) * item.units

            total_revenue += item_revenue
            total_profit += item_profit

            report_lines.append(
                f"Product: {item.product}\n"
                f"Quantity: {item.units}\n"
                f"Revenue: ${item_revenue:.2f}\n"
                f"Profit: ${item_profit:.2f}\n"
            )

        report_lines.append(f"TOTAL Revenue: ${total_revenue:.2f}")
        report_lines.append(f"TOTAL Profit: ${total_profit:.2f}")
        report_text = "\n".join(report_lines)
        messagebox.showinfo("Revenue Report", report_text)

    # Buttons
    tk.Button(owner_win, text="Add Item", command=add_item).grid(row=5, column=0, columnspan=2, pady=10)
    tk.Button(owner_win, text="Remove Item", command=remove_item).grid(row=6, column=0, columnspan=2, pady=5)
    tk.Button(owner_win, text="Back", command=lambda: [root.deiconify(), owner_win.destroy()]).grid(row=7, column=0, pady=5)
    tk.Button(owner_win, text="Quit", command=root.destroy).grid(row=7, column=1, pady=5)
    tk.Button(owner_win, text="Print Revenue Report", command=print_report).grid(row=8, column=0, columnspan=2, pady=5)

    load_inventory()

# === Customer Window (placeholder) ===
def window_customer():
    """
    Opens the customer window allowing purchase of multiple products

    parameters:
    none

    return:
    None
    """
    root.withdraw()
    customer_win = tk.Toplevel(root)
    customer_win.geometry("500x500")
    customer_win.title("Customer Window")

    global inventory
    if os.path.exists("inventory_data.pkl"):
        try:
            with open("inventory_data.pkl", "rb") as file:
                inventory = pickle.load(file)
        except Exception as e:
            messagebox.showerror("Error", f"Could not load inventory: {e}")
            customer_win.destroy()
            return
    else:
        messagebox.showerror("No Inventory", "No saved inventory found.")
        customer_win.destroy()
        return

    if not inventory:
        messagebox.showerror("No Inventory", "No products available.")
        customer_win.destroy()
        return

    # === Shopping Cart and UI Setup ===
    cart = []

    tk.Label(customer_win, text="Select Product:").grid(row=0, column=0, padx=10, pady=5)
    product_var = tk.StringVar(customer_win)
    product_var.set(inventory[0].product)
    product_menu = tk.OptionMenu(customer_win, product_var, *[item.product for item in inventory])
    product_menu.grid(row=0, column=1, padx=10, pady=5)

    tk.Label(customer_win, text="Enter Quantity:").grid(row=1, column=0, padx=10, pady=5)
    quantity_entry = tk.Entry(customer_win)
    quantity_entry.grid(row=1, column=1, padx=10, pady=5)

    cart_display = tk.Text(customer_win, height=10, width=50, state="disabled")
    cart_display.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

    def update_cart_display():
        '''
        Updates the cart according to the selections

        Parameters:
            None

        Return:
            None
        '''
        cart_display.config(state="normal")
        cart_display.delete("1.0", tk.END)
        for item, qty in cart:
            line = f"{item.product} - ${item.sale_price:.2f} each - quantity: {qty} - ${item.sale_price * qty:.2f}\n"
            cart_display.insert(tk.END, line)
        cart_display.config(state="disabled")

    def add_to_cart():
        """
            Adds product to cart,validating the stock

            parameters:
            none

            return:
            None
            """
        selected_product = product_var.get()
        qty_str = quantity_entry.get()

        try:
            qty = int(qty_str)
            if qty <= 0:
                raise ValueError("Quantity must be positive.")
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid quantity.")
            return

        for item in inventory:
            if item.product == selected_product:
                # Get how many units are already in the cart
                current_cart_qty = 0
                for cart_item, cart_qty in cart:
                    if cart_item.product == item.product:
                        current_cart_qty = cart_qty
                        break

                if qty + current_cart_qty > item.units:
                    messagebox.showerror("Stock Error",
                                         f"Only {item.units} units of {item.product} available. You already have {current_cart_qty} in the cart.")
                    return

                # Add or update the cart
                for i, (cart_item, cart_qty) in enumerate(cart):
                    if cart_item.product == item.product:
                        cart[i] = (cart_item, cart_qty + qty)
                        break
                else:
                    cart.append((item, qty))

                update_cart_display()
                quantity_entry.delete(0, tk.END)
                return

        messagebox.showerror("Product Error", "Selected product not found.")

    def confirm_purchase():
        """
        completes the purchase by updating the inventory and showing the receipt

        Parameters:
        None

        Returns:
        None
        """
        if not cart:
            messagebox.showwarning("Empty Cart", "Add items before confirming purchase.")
            return

        receipt_lines = []
        total_cost = 0

        for item, qty in cart:
            if qty > item.units:
                messagebox.showerror("Stock Error", f"Not enough stock for {item.product}.")
                return
            item.units -= qty
            line_total = item.sale_price * qty
            total_cost += line_total
            receipt_lines.append(f"{item.product} - ${item.sale_price:.2f} each - quantity: {qty} - ${line_total:.2f}")

        tax = total_cost * 0.07
        final_total = total_cost + tax
        receipt_lines.append(f"\nSubtotal: ${total_cost:.2f}")
        receipt_lines.append(f"Tax (7%): ${tax:.2f}")
        receipt_lines.append(f"Total: ${final_total:.2f}")

        save_inventory(inventory)
        messagebox.showinfo("Receipt", "\n".join(receipt_lines))
        customer_win.destroy()
        root.deiconify()

    # Buttons
    tk.Button(customer_win, text="Add to Cart", command=add_to_cart).grid(row=2, column=0, columnspan=2, pady=5)
    tk.Button(customer_win, text="Confirm purchase and Print receipt", command=confirm_purchase).grid(row=4, column=0, columnspan=2, pady=10)
    tk.Button(customer_win, text="Back", command=lambda: [root.deiconify(), customer_win.destroy()]).grid(row=5, column=0, pady=5)
    tk.Button(customer_win, text="Quit", command=lambda: [save_inventory(inventory), root.destroy()]).grid(row=5, column=1, pady=5)


# === Main Menu ===
tk.Label(root, text="You use this program for:").grid(row=0, column=0, padx=10, pady=10)
tk.Button(root, text="for view store", command=window_owner).grid(row=1, column=0, pady=10)
tk.Button(root, text="for show customer", command=window_customer).grid(row=2, column=0, pady=10)

root.mainloop()