from read import read_inventory
from write import write_inventory, save_invoice
import operations

inventory_file = "stock.txt"
# Set Header
header = ['ID', 'MANUFACTURER', 'ITEM', 'QUANTITY', 'COST']

# Get Inventory data adn set it to global variable
# The name starts with _ because I have to access the inventory variable in different places
# Populate the _inventory with list of dict (items from stock file)
_inventory = read_inventory(inventory_file)
# Clear the screen
operations.clear_screen()
# Define Infinite Loop; Will run infinitely until it is broken
while True:
    # Print Welcome Page
    print("#"*90)
    print(" "*30,"Welcome to BRJ furniture")
    print("#"*90)
    # Print Inventory Items
    print(operations.generate_table("Inventory", _inventory))
    # Print Menu
    print("Select an option")
    print("1. Add new Item")
    print("2. Update Inventory")
    print("3. Record Sales")
    print("0. Exit")
    try:
        # Get User Input
        customer_input = int(input("Enter the option to continue: "))
        # Add New Item
        if customer_input == 1:
            # Pass global inventory to add_new_item
            new_cart = operations.add_new_item(_inventory)
            # Add new items to cart and save inventory
            # Add Item to List
            # [1,2,3].append(4) --> [1,2,3,4]
            # Extend Current List with New List
            # [1,2,3].extend([4,5]) --> [1,2,3,4,5]
            _inventory.extend(new_cart)
            # Write the Stoct Txt file
            write_inventory(inventory_file, _inventory)
            # Generate Invoice with Cart
            invoice = operations.create_invoice(new_cart)
            print(invoice)
            # Save Invoice as New File
            filename = save_invoice(invoice)
            input("Press Enter to Continue")
            operations.clear_screen("New Invoice " + filename)
        # Update Inventory
        elif customer_input == 2:
            # Get Product ID
            product_id = int(input("Enter Product ID: "))
            filtered_data = []
            for item in _inventory:
                if int(item["ID"]) == product_id:
                    filtered_data.append(item)
            if len(filtered_data) == 0:
                operations.clear_screen("Product Not Found")
            else:
                # Update Product Qty and save inventory
                item = filtered_data[0]
                print("Item Manufacturer:", item['MANUFACTURER'])
                print("Item Name:", item['ITEM'])
                print("Current Stock:", item['QUANTITY'])
                # Get Stocks to add from USER
                Add_Stock= int(input("Add Stocks (INT):"))
                if Add_Stock<=0:
                    raise Exception("Quantity Cannot be less then 0")   
                new_stocks = int((item['QUANTITY']) )+Add_Stock
                item['QUANTITY'] = new_stocks
                write_inventory(inventory_file, _inventory)
                input("Press Enter to Continue")
                operations.clear_screen("Inventory Updated")
        # Record Sales
        elif customer_input == 3:
            customer_name = input("Enter Customer Name:")
            cart = operations.record_sales(_inventory)
            try:
                shipping_cost = int(input("Shipping Cost:"))
            except:
                shipping_cost = 0
            # Create Invoice for Customer
            invoice = operations.create_invoice(cart, customer_name, shipping_cost)
            print(invoice)
            # Save Invoice      
            filename = save_invoice(invoice)
            new_inventory = operations.deduct_inventory(cart, _inventory)
            _inventory = new_inventory
            write_inventory(inventory_file, _inventory)
            print("Thankyou For Purchaes Visit Again")
            input("Press Enter to Continue")
            operations.clear_screen(" New Invoice " + filename)
        # Exit
        elif customer_input == 0:
            print("Logging Out")
            # Breaks the infinite while loop
            break
        else:
            raise Exception("Invalid Option")
    except Exception as e:
        print("Error:" + str(e))
        input("Press Enter to Continue")
        operations.clear_screen()


