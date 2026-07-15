import random
import datetime
import write

def new_filename():
    """
    Summary: Generates a unique filename for invoices using current datetime and random number.
    Parameters: None
    Variables:
        now (datetime): Current datetime
        date_part (str): Date components
        time_part (str): Time components
        random_num (int): Random number between 1–100
    Returns (str): Unique filename
    Raises: None
    """
    now = datetime.datetime.now()
    date_part = str(now.year) + str(now.month) + str(now.day)
    time_part = str(now.hour) + str(now.minute) + str(now.second)
    random_num = random.randint(1, 100)
    return "Invoice_" + date_part + "_" + time_part + "_" + str(random_num) + ".txt"

def generate_sales_invoice(customer, items, total_amount):
    """
    Summary: Generates and prints a sales invoice for the customer including free items.
    Parameters:
        customer (str): Customer name
        items (list): List of purchased item dictionaries
        total_amount (float): Total cost of purchase excluding free items
    Returns: None
    Raises: None
    """
    filename = "invoice_sales_" + customer.replace(" ", "") + ".txt"
    file = open(filename, "w")
    file.write("Customer Name: " + customer + "\n")
    file.write("Items Purchased:\n")
    for item in items:
        file.write(item["name"] + " | Brand: " + item["brand"] + " | Quantity (w/ free): " + str(item["quantity_with_free"]) + " | Unit Price: Rs." + str(round(item["sell_price"], 2)) + "\n")

    grand_total = total_amount
    file.write("\nTotal (excluding free): Rs." + str(round(total_amount, 2)) + "\n")
    file.write("Grand Total: Rs." + str(round(grand_total, 2)) + "\n")
    file.write("\n===== BILL SUMMARY =====\n")
    file.write("Thank you for shopping with us!\n")
    file.close()

    print("\n===== SALES INVOICE =====")
    print("Customer Name: " + customer)
    print("Items Purchased:")
    for item in items:
        print(item["name"] + " | Brand: " + item["brand"] + " | Quantity (w/ free): " + str(item["quantity_with_free"]) + " | Unit Price: Rs." + str(round(item["sell_price"], 2)))
    print("\nTotal (excluding free): Rs." + str(round(total_amount, 2)))
    print("Grand Total: Rs." + str(round(grand_total, 2)))
    print("\n===== BILL SUMMARY =====")
    print("Thank you for shopping with us!\n")

def generate_restock_invoice(supplier, items, total_amount):
    """
    Summary: Generates and prints a restock invoice for the supplier including markup pricing and VAT.
    Parameters:
        supplier (str): Supplier name
        items (list): List of restocked item dictionaries
        total_amount (float): Total restock cost
    Returns: None
    Raises: None
    """
    filename = "invoice_restock_" + supplier.replace(" ", "") + ".txt"
    file = open(filename, "w")
    file.write("Supplier Name: " + supplier + "\n")
    file.write("Items Restocked:\n")
    for item in items:
        sell_price = item["cost_price"] * 2
        line = item["name"] + " | Brand: " + item["brand"] + " | Quantity: " + str(item["quantity"]) + " | Cost Price: Rs." + str(round(item["cost_price"], 2)) + " | Markup Price: Rs." + str(round(sell_price, 2)) + "\n"
        file.write(line)
    vat = total_amount * 0.13
    grand_total = total_amount + vat
    file.write("\nTotal Restock Cost: Rs." + str(round(total_amount, 2)) + "\n")
    file.write("VAT (13%): Rs." + str(round(vat, 2)) + "\n")
    file.write("Grand Total: Rs." + str(round(grand_total, 2)) + "\n")
    file.write("\n===== STOCK UPDATED =====\n")
    file.close()

    print("\n===== RESTOCK INVOICE =====")
    print("Supplier Name: " + supplier)
    print("Items Restocked:")
    for item in items:
        markup_price = item["cost_price"] * 2
        cost_str = "Cost Price: Rs." + str(round(item["cost_price"], 2))
        markup_str = "Markup Price: Rs." + str(round(markup_price, 2))
        print(item["name"] + " | Brand: " + item["brand"] + " | Quantity: " + str(item["quantity"]) + " | " + cost_str + " | " + markup_str)
    print("\nTotal Restock Cost: Rs." + str(round(total_amount, 2)))
    print("VAT (13%): Rs." + str(round(vat, 2)))
    print("Grand Total: Rs." + str(round(grand_total, 2)))
    print("\n===== STOCK UPDATED =====")
    print("Restock completed successfully!\n")

def display_products(products):
    """
    Summary: Displays all available products in a formatted table.
    Parameters:
        products (list): List of product dictionaries
    Returns: None
    Raises: None
    """
    if len(products) == 0:
        print("No products available.\n")
        return
    print("Available Products:\n")
    print("No.  Name                     Brand           Qty    Price(Rs)   Country")
    print("--------------------------------------------------------------------------")
    for i in range(len(products)):
        p = products[i]
        sell_price = p["cost_price"] * 2
        name_space = " " * (25 - len(p["name"]))
        brand_space = " " * (15 - len(p["category"]))
        qty_space = " " * (7 - len(str(p["quantity"])))
        price_space = " " * (11 - len(str(round(sell_price, 2))))
        print(str(i+1) + "    " + p["name"] + name_space + p["category"] + brand_space + str(p["quantity"]) + qty_space + str(round(sell_price, 2)) + price_space + p["country"])
    print("--------------------------------------------------------------------------")

def make_sale(products):
    """
    Summary: Handles the process of selling products.
    Parameters:
        products (list): List of product dictionaries
    Variables:
        sale_items (list): Purchased product details
    Returns (list): Updated product list
    Raises: None
    """
    display_products(products)
    customer = input("Enter customer name: ")
    sale_items = []
    total = 0
    while True:
        choice = input("Enter product number to purchase or 'done' to finish: ")
        if choice.lower() == "done":
            break
        try:
            index = int(choice) - 1
            if index >= 0 and index < len(products):
                qty = input("Enter quantity to buy: ")
                try:
                    qty = int(qty)
                    if qty <= 0:
                        print("Invalid input. Please enter a number greater than 0.\n")
                        continue
                except:
                    print("Invalid quantity.\n")
                    continue
                free_items = qty // 3
                total_qty = qty + free_items
                if products[index]["quantity"] >= total_qty:
                    sell_price = products[index]["cost_price"] * 2
                    total = total + (qty * sell_price)
                    products[index]["quantity"] = products[index]["quantity"] - total_qty
                    product_found = False
                    for item in sale_items:
                        if item["name"] == products[index]["name"]:
                            item["quantity_with_free"] += total_qty
                            product_found = True
                            break
                    if not product_found:
                        sale_items.append({
                            "name": products[index]["name"],
                            "brand": products[index]["category"],
                            "quantity_with_free": total_qty,
                            "sell_price": sell_price
                        })
                else:
                    print("Not enough stock.\n")
            else:
                print("Invalid product number.\n")
        except:
            print("Invalid input.\n")
    if len(sale_items) > 0:
        generate_sales_invoice(customer, sale_items, total)
        print("Invoice generated!\n")
    return products

def restock_products(products):
    """
    Summary: Handles the process of restocking products.
    Parameters:
        products (list): List of product dictionaries
    Returns (list): Updated product list
    
    Raises: None
    """
    display_products(products)
    supplier = input("Enter supplier name: ")
    restock_items = []
    total_cost = 0
    while True:
        choice = input("Enter product number to restock or 'done' to finish: ")
        if choice.lower() == "done":
            break
        try:
            index = int(choice) - 1
            if index >= 0 and index < len(products):
                qty = input("Enter quantity to restock: ")
                try:
                    qty = int(qty)
                except:
                    print("Invalid quantity.\n")
                    continue

                change_price = input("Do you want to update the cost price? (yes/no): ")
                if change_price.lower() == "yes":
                    new_price = input("Enter new cost price: ")
                    try:
                        new_price = float(new_price)
                        if new_price >= 0:
                            products[index]["cost_price"] = new_price
                        else:
                            print("Cost price must be positive. Skipping price update.\n")
                    except:
                        print("Invalid price. Skipping price update.\n")

                total_cost += qty * products[index]["cost_price"]
                restock_items.append({
                    "name": products[index]["name"],
                    "brand": products[index]["category"],
                    "quantity": qty,
                    "cost_price": products[index]["cost_price"]
                })
            else:
                print("Invalid product number.\n")
        except:
            print("Invalid input.\n")
    if len(restock_items) > 0:
        generate_restock_invoice(supplier, restock_items, total_cost)
        print("Restock invoice generated!\n")
    return products
