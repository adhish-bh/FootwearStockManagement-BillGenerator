"""
main.py

This is the controller script for the SpeedzWear Wholesale Shoe Management System.
It handles user interaction via a command-line menu interface and delegates stock
operations such as viewing inventory, selling to customers, restocking from vendors,
and saving stock updates to separate modules.

Modules Used:
- read.py: For reading the initial stock data from a file
- operation.py: For handling business logic of selling and restocking
- write.py: For generating invoices and saving stock files
"""

from read import StockReader
from write import StockWriter
from operations import WholesaleOperations

STOCK_FILE = "shoes.txt"

def main():
    """
    Entry point of the application. Provides the main menu loop where users
    can choose to display stock, sell products, restock products, or exit.

    Actions:
    1. Show Stock – Displays current stock table.
    2. Sell Product – Starts customer purchase flow.
    3. Restock Product – Starts vendor restock flow.
    4. Save and Exit – Writes updated stock to file and exits.
    """
    items = StockReader.load_stock(STOCK_FILE)

    while True:
        print("=== SPEEDZWEAR WHOLESALE SYSTEM ===")
        print("1) Display Stock")
        print("2) Sell (Customer)")
        print("3) Restock (Vendor)")
        print("4) Save & Exit")
        choice = input("Choose option: ").replace("\n","").replace("\r","")

        if choice == "1":
            WholesaleOperations.show_stock(items)
        elif choice == "2":
            WholesaleOperations.sell_flow(items)
        elif choice == "3":
            WholesaleOperations.restock_flow(items)
        elif choice == "4":
            StockWriter.save_stock(STOCK_FILE, items)
            print("Saved. Goodbye.")
            break
        else:
            print("  [!] Invalid choice. Pick 1-4.")

if __name__ == "__main__":
    main()
