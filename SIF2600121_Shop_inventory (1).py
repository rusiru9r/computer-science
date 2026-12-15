
items = {}
sales = {}


def get_integer(message):
    while True:
        value = int(input(message))

        if value >= 0:
            return value
        else:
            print("Invalid number. Please try again.")


def get_price(message):
    while True:
        value = float(input(message))

        if value > 0:
            return value
        else:
            print("Price must be greater than zero.")


def find_item(code):
    return items.get(code)


def add_item():
    print("\n--- Add New Item ---")

    code = input("Enter Item Code: ").strip().upper()

    if code == "" or code in items:
        print("Invalid or existing item code.")
    else:
        name = input("Enter Item Name: ").strip()

        if name == "":
            print("Item name cannot be empty.")
        else:
            price = get_price("Enter Unit Price: Rs. ")
            quantity = get_integer("Enter Quantity: ")

            items[code] = {
                "name": name,
                "price": price,
                "quantity": quantity
            }

            print("Item added successfully!")


def view_items():
    print("\n--- All Items ---")

    if not items:
        print("No items available.")
    else:
        for code, item in items.items():
            print(
                "Code:", code,
                "| Name:", item["name"],
                "| Price: Rs.", item["price"],
                "| Quantity:", item["quantity"]
            )


def search_item():
    code = input("Enter Item Code: ").strip().upper()
    item = find_item(code)

    if item is not None:
        print("Item Name:", item["name"])
        print("Unit Price: Rs.", item["price"])
        print("Quantity:", item["quantity"])
    else:
        print("Item not found.")


def calculate_bill(price, quantity, discount):
    subtotal = price * quantity
    discount_amount = subtotal * discount / 100
    total = subtotal - discount_amount

    return subtotal, discount_amount, total


def sell_item():
    print("\n--- Sell Item ---")

    code = input("Enter Item Code: ").strip().upper()
    item = find_item(code)

    if item is None:
        print("Item not found.")
    else:
        quantity = get_integer("Enter Quantity to Sell: ")

        while quantity == 0:
            print("Quantity must be greater than zero.")
            quantity = get_integer("Enter Quantity to Sell: ")

        if quantity > item["quantity"]:
            print("Not enough stock available.")
        else:
            discount = float(input("Enter Discount Percentage (0-100): "))

            while discount < 0 or discount > 100:
                print("Enter a discount between 0 and 100.")
                discount = float(input("Enter Discount Percentage: "))

            subtotal, discount_amount, total = calculate_bill(
                item["price"], quantity, discount
            )

            item["quantity"] -= quantity

            sale_id = len(sales) + 1

            sales[sale_id] = {
                "item_name": item["name"],
                "quantity": quantity,
                "total": total
            }

            print("\n--- Customer Receipt ---")
            print("Item:", item["name"])
            print("Quantity:", quantity)
            print("Unit Price: Rs.", item["price"])
            print("Subtotal: Rs.", round(subtotal, 2))
            print("Discount:", discount, "%")
            print("Discount Amount: Rs.", round(discount_amount, 2))
            print("Total: Rs.", round(total, 2))
            print("Sale completed successfully!")


def restock_item():
    code = input("Enter Item Code: ").strip().upper()
    item = find_item(code)

    if item is None:
        print("Item not found.")
    else:
        if item["quantity"] <= 5:
            quantity = get_integer("Enter Quantity to Add: ")

            while quantity == 0:
                print("Quantity must be greater than zero.")
                quantity = get_integer("Enter Quantity to Add: ")

            item["quantity"] += quantity

            print("Stock updated successfully!")
            print("New Quantity:", item["quantity"])
        else:
            print("Stock is sufficient. No need to restock.")


def show_low_stock():
    print("\n--- Low Stock Items ---")

    found = False

    for code, item in items.items():
        if item["quantity"] < 5:
            print(
                code, "-", item["name"],
                "| Quantity:", item["quantity"]
            )
            found = True

    if not found:
        print("No low stock items.")


def update_item():
    code = input("Enter Item Code: ").strip().upper()
    item = find_item(code)

    if item is None:
        print("Item not found.")
    else:
        name = input("Enter New Name (Enter to keep old name): ").strip()

        if name != "":
            item["name"] = name

        price = input("Enter New Price (Enter to keep old price): ")

        if price != "":
            new_price = float(price)

            if new_price > 0:
                item["price"] = new_price
            else:
                print("Invalid price. Old price kept.")

        print("Item updated successfully!")


def delete_item():
    code = input("Enter Item Code: ").strip().upper()

    if code not in items:
        print("Item not found.")
    else:
        confirmation = input("Confirm deletion (yes/no): ").lower()

        if confirmation == "yes":
            del items[code]
            print("Item deleted successfully!")
        else:
            print("Deletion cancelled.")


def calculate_total_stock_value():
    total = 0

    for item in items.values():
        total += item["price"] * item["quantity"]

    print("Total Stock Value: Rs.", round(total, 2))


def generate_sales_report():
    print("\n--- Sales Report ---")

    if not sales:
        print("No sales recorded.")
    else:
        total_income = 0
        total_items = 0

        for sale_id, sale in sales.items():
            total_income += sale["total"]
            total_items += sale["quantity"]

            print(
                "Sale ID:", sale_id,
                "| Item:", sale["item_name"],
                "| Quantity:", sale["quantity"],
                "| Total: Rs.", round(sale["total"], 2)
            )

        print("Total Transactions:", len(sales))
        print("Total Items Sold:", total_items)
        print("Total Sales Income: Rs.", round(total_income, 2))


def main():
    while True:
        print("\n===== SMART SHOP INVENTORY SYSTEM =====")
        print("1. Add New Item")
        print("2. View All Items")
        print("3. Search Item")
        print("4. Sell Item")
        print("5. Restock Item")
        print("6. Show Low Stock Items")
        print("7. Update Item Details")
        print("8. Delete Item")
        print("9. Calculate Total Stock Value")
        print("10. Generate Sales Report")
        print("11. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_item()
        elif choice == "2":
            view_items()
        elif choice == "3":
            search_item()
        elif choice == "4":
            sell_item()
        elif choice == "5":
            restock_item()
        elif choice == "6":
            show_low_stock()
        elif choice == "7":
            update_item()
        elif choice == "8":
            delete_item()
        elif choice == "9":
            calculate_total_stock_value()
        elif choice == "10":
            generate_sales_report()
        elif choice == "11":
            print("Thank you for using Smart Shop!")
            break
        else:
            print("Invalid choice. Please select 1-11.")


if __name__ == "__main__":
    main()
