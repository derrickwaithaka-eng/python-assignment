class Inventory:
    def __init__(self):
        self.items = {}

    def add_item(self, item_id, item_name, stock_count, price):
        self.items[item_id] = {
            "item_name": item_name,
            "stock_count": stock_count,
            "price": price,
        }

    def update_item(self, item_id, item_name=None, stock_count=None, price=None):
        if item_id not in self.items:
            print(f"Item ID '{item_id}' not found.")
            return
        if item_name is not None:
            self.items[item_id]["item_name"] = item_name
        if stock_count is not None:
            self.items[item_id]["stock_count"] = stock_count
        if price is not None:
            self.items[item_id]["price"] = price

    def check_item_details(self, item_id):
        if item_id not in self.items:
            return f"Item ID '{item_id}' not found."
        details = self.items[item_id]
        return (
            f"ID: {item_id} | Name: {details['item_name']} | "
            f"Stock: {details['stock_count']} | Price: ${details['price']:.2f}"
        )


if __name__ == "__main__":
    store_inv = Inventory()
    store_inv.add_item("INV-01", "Notebook", 25, 4.50)
    store_inv.add_item("INV-02", "Gel Pen", 60, 1.25)

    print(store_inv.check_item_details("INV-01"))
    store_inv.update_item("INV-01", stock_count=18, price=5.00)
    print(store_inv.check_item_details("INV-01"))
