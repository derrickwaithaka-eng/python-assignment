# Part 1: Variables and Data Types
store_name = "Cornerstone Market"
tax_rate = 0.08
free_bag_limit = 3
is_store_open = True

# Part 2: User Input and Type Conversion
first_name = input("Enter customer's first name: ")
item_price = float(input("Enter item price: "))
quantity = int(input("Enter quantity of items purchased: "))
member_status = input("Is the customer a loyalty member? (yes/no): ")

# Part 3: Arithmetic Operators
subtotal = item_price * quantity
tax_amount = subtotal * tax_rate
total_cost = subtotal + tax_amount

# Part 4: Comparison and Logical Operators
gets_free_bag = quantity >= free_bag_limit
is_member = member_status.strip().lower() == "yes"
gets_discount = is_member and subtotal >= 20.0

# Part 5: Multi-Operator Expressions and Output
final_total = total_cost - (5.0 * gets_discount)

print("\n--- RECEIPT ---")
print(f"Store: {store_name}")
print(f"Customer: {first_name}")
print(f"Final Total: ${round(final_total, 2):.2f}")
print(f"Free Reusable Bag: {gets_free_bag}")
print(f"Loyalty Discount Applied: {gets_discount}")

# Part 6: Cash Payment & Change Calculation
cash_tendered = float(input("\nEnter cash tendered: "))
rounded_total = round(final_total, 2)
is_payment_enough = cash_tendered >= rounded_total
change_due = round(cash_tendered - rounded_total, 2)

print(f"Payment Enough: {is_payment_enough}")
print(f"Change Due: ${change_due:.2f}")

# Part 7: Inventory Update & Store Status Check
starting_stock = 50
remaining_stock = starting_stock - quantity
needs_restock = remaining_stock < 10 or remaining_stock == 0
ready_for_next_customer = is_store_open and remaining_stock > 0

print("\n--- MANAGER SUMMARY ---")
print(f"Remaining Stock: {remaining_stock}")
print(f"Needs Restock: {needs_restock}")
print(f"Ready for Next Customer: {ready_for_next_customer}")
