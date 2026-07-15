import read
import write
import operations

def main():
    """
    Summary: Main loop to drive the system.
    Parameters: None
    Returns: None
    Raises: None
    """
    filename = "products.txt"
    # it has infinite loop to keep showing the menu until the user is exist
    while True:
        #it has read the current product list from the file

        products = read.read_products(filename)
        # Displaying the main meanu
        print("==== Skin Care Product Sale System ====")
        print("1. Display Products\n2. Make a Sale\n3. Restock Products\n4. Exit\n")
         # taking the user's menu choice
        choice = input("Enter your choice: ")
        # if the user choose to display the product
        if choice == "1":
            
            operations.display_products(products)
        elif choice == "2":
            updated_products = operations.make_sale(products)
            write.save_products(filename, updated_products)
        elif choice == "3":
            updated_products = operations.restock_products(products)
            write.save_products(filename, updated_products)
        elif choice == "4":
            print("Exiting program.\n")
            break
        # If the user has enter the valid code
        else:
            print("Invalid choice.\n")

# Run the application
main()
