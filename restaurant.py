class Restaurant:
    def __init__(self):
        self.menu_items = {}
        self.book_table = []
        self.customer_orders = []

    def add_item_to_menu(self, item_name, price):
        self.menu_items[item_name] = price

    def book_tables(self, table_number, customer_name):
        self.book_table.append({"table": table_number, "customer": customer_name})

    def customer_order(self, table_number, item_name):
        if item_name not in self.menu_items:
            print(f"'{item_name}' is not on the menu.")
            return
        self.customer_orders.append({
            "table": table_number,
            "item": item_name,
            "price": self.menu_items[item_name],
        })

    def print_menu(self):
        print("\n--- MENU ---")
        for item, price in self.menu_items.items():
            print(f"{item}: ${price:.2f}")

    def print_reservations(self):
        print("\n--- TABLE RESERVATIONS ---")
        for booking in self.book_table:
            print(f"Table {booking['table']} -> {booking['customer']}")

    def print_orders(self):
        print("\n--- CUSTOMER ORDERS ---")
        for order in self.customer_orders:
            print(f"Table {order['table']} ordered {order['item']} (${order['price']:.2f})")


if __name__ == "__main__":
    restaurant = Restaurant()
    restaurant.add_item_to_menu("Burger", 10.50)
    restaurant.add_item_to_menu("Pasta", 12.00)
    restaurant.add_item_to_menu("Juice", 4.00)

    restaurant.book_tables(1, "Derrick")
    restaurant.book_tables(2, "Amina")

    restaurant.customer_order(1, "Burger")
    restaurant.customer_order(2, "Pasta")

    restaurant.print_menu()
    restaurant.print_reservations()
    restaurant.print_orders()
