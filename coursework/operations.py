"""
operation.py

Contains the main operational logic of the SpeedzWear Wholesale System.
Includes functionalities for displaying stock, selling to customers,
and restocking from vendors.

Uses:
- show_stock(): Display current stock in tabular format.
- sell_flow(): Handle customer purchases and discount calculations.
- restock_flow(): Handle vendor restocking and update inventory accordingly.
"""

from write import StockWriter

class WholesaleOperations:
    """
    Class that encapsulates the main operational workflows for wholesale transactions.
    """

    def _discount_for_line(origin, qty):
        """
        Calculates applicable discount for a line item based on origin and quantity.

        Parameters:
            origin (str): 'domestic' or 'imported'
            qty (int): Quantity being purchased

        Returns:
            float: Discount rate (e.g., 0.12 for 12%)
        """
        if qty > 10:
            if origin == "domestic":
                return 0.12
            return 0.05
        return 0.0

    def show_stock(items):
        """
        Prints the current stock in a formatted table.

        Parameters:
            items (list of dict): The current stock list.
        """
        if not items:
            print("\n[Stock is empty]\n")
            return
        print("\n---- CURRENT STOCK ----")
        print("{:>3} {:25} {:15} {:>5} {:>10} {:>15}".format("No", "Type", "Brand", "Qty", "Rate", "Origin"))
        print("-" * 78)
        for it in items:
            print("{:>3} {:25} {:15} {:>5} {:>10.2f} {:>15}".format(
                it["no"], it["type"], it["brand"], it["qty"], it["rate"], it["origin"]
            ))
        print("-" * 78 + "\n")

    def sell_flow(items):
        """
        Handles the sales process with a customer.

        - Prompts for customer name
        - Accepts product number and quantity
        - Applies conditional discounts
        - Updates stock and generates a customer invoice

        Parameters:
            items (list of dict): The current stock list (will be updated).
        """
        customer = input("Customer name: ")
        if customer.replace(" ", "") == "":
            print("  [!] Customer name required.")
            return

        cart = []
        while True:
            raw = input("Enter as 'No,Qty' or 'done': ")
            if raw.lower().replace(" ", "") == "done":
                break

            parts = raw.replace("\n", "").replace("\r", "").split(",")
            if len(parts) != 2:
                print("  [!] Format: No,Qty")
                continue

            try:
                no = int(parts[0])
                qty = int(parts[1])
                if qty <= 0:
                    raise ValueError
            except:
                print("  [!] Invalid input.")
                continue

            found = next((it for it in items if it["no"] == no), None)

            if not found:
                print("  [!] Shoe not found.")
                continue
            if found["qty"] < qty:
                print("  [!] Not enough stock. Available: " + str(found["qty"]))
                continue

            disc = WholesaleOperations._discount_for_line(found["origin"], qty)
            line_total = (found["rate"] * qty) * (1.0 - disc)

            cart.append({
                "no": found["no"],
                "type": found["type"],
                "brand": found["brand"],
                "qty": qty,
                "rate": found["rate"],
                "disc": disc,
                "line_total": line_total
            })
            found["qty"] -= qty

        if not cart:
            print("  [!] No items in cart.")
            return

        gross = sum(item["rate"] * item["qty"] for item in cart)
        discounted = sum(item["line_total"] for item in cart)
        total_discount = gross - discounted

        fname = StockWriter.write_customer_invoice(customer, cart, discounted, total_discount)
        print("  [+] SALE complete. Gross: {:.2f}  Discount: {:.2f}  Payable: {:.2f}".format(gross, total_discount, discounted))
        print("  [+] Customer invoice: " + fname)

    def restock_flow(items):
        """
        Handles the restocking process with a vendor.

        - Prompts for vendor name
        - Accepts multiple product entries in format 'No,Qty'
        - Updates stock quantities
        - Generates a vendor invoice for all valid restocks

        Parameters:
            items (list of dict): The current stock list (will be updated).
        """
        vendor = input("Vendor/Supplier name: ")
        if vendor.replace(" ", "") == "":
            print("  [!] Vendor name required.")
            return

        restocked_items = []

        while True:
            raw = input("Enter as 'No,Qty' or 'done': ")
            raw_no_space = raw.replace(" ", "").replace("\n", "").replace("\r", "")

            if raw_no_space.lower() == "done":
                break

            if "," not in raw:
                print("  [!] Format must be: No,Qty")
                continue

            parts = raw.split(",")
            if len(parts) != 2:
                print("  [!] Format must be: No,Qty")
                continue

            if parts[0] == "" or parts[1] == "":
                print("  [!] Both No and Qty must be provided.")
                continue

            try:
                no = int(parts[0])
                qty = int(parts[1])
                if qty <= 0:
                    print("  [!] Quantity must be greater than 0.")
                    continue
            except:
                print("  [!] No and Qty must be valid integers.")
                continue

            found = next((it for it in items if it["no"] == no), None)

            if not found:
                print("  [!] Shoe not found.")
                continue

            found["qty"] += qty
            total_cost = qty * found["rate"]

            restocked_items.append({
                "no": found["no"],
                "type": found["type"],
                "brand": found["brand"],
                "origin": found["origin"],
                "qty": qty,
                "rate": found["rate"],
                "line_total": total_cost
            })

            print("  [+] Restocked: " + found["type"] + " (" + found["brand"] + ") +" + str(qty) + "  (now: " + str(found["qty"]) + ")")

        if restocked_items:
            fname = StockWriter.write_vendor_invoice(vendor, restocked_items)
            print("  [+] Vendor restock note saved as: " + fname)
        else:
            print("  [!] No valid restocks to save.")
