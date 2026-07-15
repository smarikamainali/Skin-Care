# read.py

# Function to read product data from a file and return a list of products.
def read_products(filename):
    products = []
    try:
        file = open(filename, "r")
        lines = file.readlines()
        file.close()
        for i in range(len(lines)):
            line = lines[i]
            if line != "\n":
                parts = line.split(",")
                if len(parts) >= 6:
                    try:
                        product_id = parts[0]
                        category = parts[1]
                        name = parts[2]
                        quantity = int(parts[3])
                        cost_price = float(parts[4])
                        country = parts[5].replace("\n", "")
                        
                        if quantity >= 0 and cost_price >= 0:
                            if not category.isnumeric() and not name.isnumeric():
                                product = {
                                    "id": product_id,
                                    "category": category,
                                    "name": name,
                                    "quantity": quantity,
                                    "cost_price": cost_price,
                                    "country": country
                                }
                                products.append(product)
                    except:
                        continue
    except:
        pass
    return products
