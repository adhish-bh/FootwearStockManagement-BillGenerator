"""
read.py

Provides utility function to read stock data from a structured text file
and convert it into a list of dictionaries containing shoe details.

Each line of the file is parsed and validated to extract:
- Shoe number (int)
- Type (str)
- Brand (str)
- Quantity (int)
- Rate (float)
- Origin (str)
"""

class StockReader:
    """
    Reads the stock.txt file and returns the stock data as a list of dictionaries.
    """

    def load_stock(path):
        """
        Loads and parses the stock file.

        Parameters:
            path (str): The path to the stock file.

        Returns:
            list of dict: A list of dictionaries representing each shoe's stock entry.
        """
        items = []
        try:
            with open(path, "r") as f:
                for raw in f:
                    line = raw.replace("\n", "").replace("\r", "")
                    if line == "":
                        continue
                    parts = line.split(",")
                    if len(parts) != 6:
                        print("  [!] Skipped malformed line:", line)
                        continue

                    no_s   = parts[0]
                    s_type = parts[1]
                    brand  = parts[2]
                    qty_s  = parts[3]
                    rate_s = parts[4]
                    origin = parts[5].lower()

                    try:
                        no = int(no_s)
                        if no <= 0:
                            raise ValueError
                    except:
                        print("  [!] Invalid shoe number, skipping:", line)
                        continue

                    try:
                        qty = int(qty_s)
                        if qty < 0:
                            raise ValueError
                    except:
                        print("  [!] Invalid qty, skipping:", line)
                        continue

                    try:
                        rate = float(rate_s)
                        if rate < 0:
                            raise ValueError
                    except:
                        print("  [!] Invalid rate, skipping:", line)
                        continue

                    items.append({
                        "no": no,
                        "type": s_type,
                        "brand": brand,
                        "qty": qty,
                        "rate": rate,
                        "origin": origin
                    })

        except FileNotFoundError:
            print("  [!] " + path + " not found. Starting with empty stock.")
        return items
