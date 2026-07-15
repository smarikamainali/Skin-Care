# write.py

# Function to save product data back to the file after modifications
def save_products(filename, products):
    file = open(filename, "w")
    for p in products:
        line = p["id"] + "," + p["category"] + "," + p["name"] + "," + str(p["quantity"]) + "," + str(p["cost_price"]) + "," + p["country"] + "\n"
        file.write(line)
    file.close()

# Function to generate the sales invoice and print it
def generate_sales_invoice(customer, items, total_amount):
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

# Function to generate the restock invoice and print it
def generate_restock_invoice(supplier, items, total_amount):
    filename = "invoice_restock_" + supplier.replace(" ", "") + ".txt"
    file = open(filename, "w")
    file.write("Supplier Name: " + supplier + "\n")
    file.write("Items Restocked:\n")
    for item in items:
        sell_price = item["cost_price"] * 3
        line = item["name"] + " | Brand: " + item["brand"] + " | Quantity: " + str(item["quantity"]) + " | Cost Price: Rs." + str(round(item["cost_price"], 2)) + " | Markup Price: Rs." + str(round(sell_price, 2)) + "\n"
        file.write(line)
    vat = total_amount * 0.13
    grand_total = total_amount + vat
    file.write("\nTotal Restock Cost: Rs." + str(round(total_amount, 2)) + "\n")
    file.write("VAT (13%): Rs." + str(round(vat, 2)) + "\n")
    file.write("Grand Total: Rs." + str(round(grand_total, 2)) + "\n")
    file.write("\n===== STOCK UPDATED =====\n")
    file.close()

    # Console Output (also updated to include 'Markup Price')
    print("\n===== RESTOCK INVOICE =====")
    print("Supplier Name: " + supplier)
    print("Items Restocked:")
    for item in items:
        markup_price = item["cost_price"] * 3
        cost_str = "Cost Price: Rs." + str(round(item["cost_price"], 2))
        markup_str = "Markup Price: Rs." + str(round(markup_price, 2))
        print(item["name"] + " | Brand: " + item["brand"] + " | Quantity: " + str(item["quantity"]) + " | " + cost_str + " | " + markup_str)
    print("\nTotal Restock Cost: Rs." + str(round(total_amount, 2)))
    print("VAT (13%): Rs." + str(round(vat, 2)))
    print("Grand Total: Rs." + str(round(grand_total, 2)))
    print("\n===== STOCK UPDATED =====")
    print("Restock completed successfully!\n")

