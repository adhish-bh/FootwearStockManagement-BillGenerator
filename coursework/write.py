"""
write.py

Handles all writing and saving functionalities:
- Saving updated stock list to file
- Generating customer invoices for purchases
- Generating vendor restock notes for suppliers

Invoices and notes are saved as uniquely named text files using datetime stamps.
"""
from datetime import datetime


class StockWriter:
    """
    Provides static methods for writing invoices and saving stock data to files.
    """

    def save_stock(stock_path, items):
        """
        Writes the updated stock list back to the stock file.

        Parameters:
            stock_path (str): File path to write to.
            items (list of dict): Updated stock list to write.
        """
        with open(stock_path, "w") as f:
            i = 0
            while i < len(items):
                it = items[i]
                line = str(it["no"]) + "," + it["type"] + "," + it["brand"] + "," + str(it["qty"]) + "," + str(it["rate"]) + "," + it["origin"]
                f.write(line + ("\n" if i < len(items) - 1 else ""))
                i += 1

    def _unique_invoice_name(base_name):
        """
        Generates a unique invoice filename using the base name and current timestamp.

        Parameters:
            base_name (str): Customer or vendor name

        Returns:
            str: Unique filename ending in '.txt'
        """
        clean = base_name.replace(" ", "_")
        return clean + "_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".txt"

    def write_customer_invoice(customer_name, cart, grand_total, grand_discount):
        """
        Writes a detailed invoice for a customer transaction.

        Parameters:
            customer_name (str): Name of the customer.
            cart (list of dict): Purchased items.
            grand_total (float): Final total after discounts.
            grand_discount (float): Total discount applied.

        Returns:
            str: File name of the generated invoice.
        """
        filename = StockWriter._unique_invoice_name(customer_name)
        with open(filename, "w") as f:
            f.write("SPEEDZWEAR - CUSTOMER INVOICE\n")
            f.write("-" * 84 + "\n")
            f.write("Customer: " + customer_name + "\n")
            f.write("Date: " + str(datetime.now()) + "\n\n")
            f.write("{:>3} {:20} {:12} {:>5} {:>10} {:>7} {:>12}\n".format("No", "Type", "Brand", "Qty", "Rate", "Disc%", "Line Total"))
            f.write("-" * 84 + "\n")
            i = 0
            while i < len(cart):
                line = cart[i]
                f.write("{:>3} {:20} {:12} {:>5} {:>10.2f} {:>6.1f}% {:>12.2f}\n".format(
                    line["no"], line["type"], line["brand"], line["qty"],
                    line["rate"], line["disc"] * 100, line["line_total"]
                ))
                i += 1
            f.write("-" * 84 + "\n")
            f.write("Total Discount Applied: " + ("%.2f" % grand_discount) + "\n")
            f.write("Grand Total (NPR): " + ("%.2f" % grand_total) + "\n")
            f.write("-" * 84 + "\n")
        return filename

    def write_vendor_invoice(vendor_name, restock_list):
        """
        Writes a detailed restock note for a vendor with multiple products.

        Parameters:
            vendor_name (str): Vendor/Supplier name.
            restock_list (list of dict): List of restocked items with line totals.

        Returns:
            str: File name of the generated vendor invoice.
        """
        filename = StockWriter._unique_invoice_name(vendor_name)
        with open(filename, "w") as f:
            f.write("SPEEDZWEAR - VENDOR RESTOCK NOTE\n")
            f.write("-" * 84 + "\n")
            f.write("Vendor/Supplier: " + vendor_name + "\n")
            f.write("Date: " + str(datetime.now()) + "\n\n")
            f.write("{:>3} {:20} {:12} {:>5} {:>10} {:>12}\n".format("No", "Type", "Brand", "Qty", "Rate", "Line Total"))
            f.write("-" * 84 + "\n")

            total_cost = 0
            for item in restock_list:
                f.write("{:>3} {:20} {:12} {:>5} {:>10.2f} {:>12.2f}\n".format(
                    item["no"], item["type"], item["brand"], item["qty"],
                    item["rate"], item["line_total"]
                ))
                total_cost += item["line_total"]

            f.write("-" * 84 + "\n")
            f.write("Total Amount (NPR): " + ("%.2f" % total_cost) + "\n")
            f.write("-" * 84 + "\n")
        return filename
