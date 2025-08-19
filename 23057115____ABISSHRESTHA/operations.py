import os
from datetime import datetime

def clear_screen(message=""):
    # Clear the screen
    os.system('clear')
    # Print the custom message
    print(message)

def get_current_datetime():
    # datetime.now() get the curret time; Inbuilt Function
    # Get the datetime now as String
    return datetime.now().strftime('%Y%m%d %H:%M:%S')

def calculate_cart_total(cart):
    sum_amt = 0
    for item in cart:
        item_cost = int(item['COST'])
        item_qty = int(item['QUANTITY'])
        total = item_cost * item_qty
        # Add the total to sum_amt
        # sum_amt = sum_amt + total
        sum_amt += total
    return sum_amt

def calculate_vat(amt):
    # Round is inbuilt python function
    return round(amt * 0.13, 2)

# Print the Inventory File in Table format
def generate_table(title, data):
    # Define empty string variable
    result = ""
    # Concat string to the result string variable
    result = result + title + "\n"
    result = result + "-"*90 + "\n"
    result = result + "ID    MANUFACTURER                        ITEM                      QUANTITY   COST\n"
    result = result + "-"*90 + "\n"
    # Loop the data
    for item in data:
        # item is dict
        # Get individual values and set them to variable
        item_ID = item['ID']
        item_MANUFACTURER = item['MANUFACTURER']
        item_ITEM = item['ITEM']
        item_QUANTITY = item['QUANTITY']
        item_COST = item['COST']
        # Logic Socha
        result = result + item_ID + ((5 - len(item_ID)) * " ") + item_MANUFACTURER + ((35 - len(item_MANUFACTURER)) * " ") + item_ITEM + ((25 - len(item_ITEM)) * " ") + str(item_QUANTITY) + ((10 - len(str(item_QUANTITY))) * " ") + "$"+str(item_COST) + ((10 - len(item_COST)) * " ") + "\n"
    result = result + ("-"*90)
    # Return the result string variable
    return result

def add_new_item(current_inventory):
    new_item_cart = []
    # Get the Last ID
    # With loop replace max_id with the item id if item id is greater than max
    max_id = 0
    for item in current_inventory:
        item_id = int(item['ID'])
        # If itemId is greater than max id, replace max_id value with item_id
        if item_id > max_id:
            max_id = item_id
    # Set response to Y in default
    response = "Y"
    while True:
        if response == "Y":
            # Get new ID by adding 1
            max_id += 1
            # Create new item dict
            new_item = {}
            new_item["ID"] = str(max_id)
            new_item["MANUFACTURER"] = input("Manufacturer Name:")
            new_item["ITEM"] = input("Item Name:")
            new_item["QUANTITY"] = str(input("Quantity (INT):"))
            new_item["COST"] = str(input("Cost (INT):"))
            # If QTY/Cost is less than or equal to 0; throw error
            if int(new_item["QUANTITY"])<=0:
                raise Exception("Quantity Cannot be less then 0")   
            if int(new_item["COST"])<=0:
                raise Exception("COST CANNOT BE LESS THEN 0")   
            new_item_cart.append(new_item)
            response = input("Type N to Exit/ Y To Add:").upper()
        elif response == "N":
            break
        else:
            print("Wrong Input, Please try Again")
            response = input("Type N to Exit/ Y To Add:").upper()
    return new_item_cart


def create_invoice(cart, customer="", shipping = 0):
    current_date = get_current_datetime()
    cart_table = generate_table("Cart", cart)
    total = calculate_cart_total(cart)
    cal_vat = calculate_vat(total)
            
    invoice = ""
    # If customer name is not empty string
    if customer != "":
        invoice = invoice + "Customer: " + customer + "\n"
    invoice = invoice + "Transaction Date: " + current_date + "\n"
    invoice = invoice + cart_table + "\n"
    invoice = invoice + "Total: $" + str(total) + "\n"
    invoice = invoice + "VAT: $" + str(cal_vat) + "\n"
    if shipping == 0:
        invoice = invoice + "New Total: $" + str(total + cal_vat) + "\n"
    else:
        invoice = invoice + "Shipping: $" + str(shipping) + "\n"
        invoice = invoice + "New Total: $" + str(total + cal_vat + shipping) + "\n"


    return invoice


def record_sales(current_inventory):
    cart = []
    print("Press Enter to Exit")
    while True:
        response = input("Enter Product ID:")
        if response == None or response == "":
            break
        product_id = int(response)
        filtered_data = []
        for item in current_inventory:
            if int(item["ID"]) == product_id:
                filtered_data.append(item)

        if len(filtered_data) > 0:
            item = filtered_data[0]
            print("Item Name", item['MANUFACTURER'], item['ITEM'])
            print("Current Stock:", item['QUANTITY'])
            response = input("Purchase Qty (INT):")
            if int(response)<=0:
                raise Exception("Quantity Cannot be less then 0")   
            # isdigit only check either it is digit or not 
            if response.isdigit():
                if int(response) > int(item['QUANTITY']):
                    print("Quantity Exceeded! Try Again !!")
                else:
                    new_item = {}
                    new_item["ID"] = item["ID"]
                    new_item["MANUFACTURER"] = item["MANUFACTURER"]
                    new_item["ITEM"] = item["ITEM"]
                    new_item["QUANTITY"] = response
                    new_item["COST"] = item["COST"]
                    cart.append(new_item)
        else:
            print("Product Not Found")
    return cart


def deduct_inventory(cart, inventory):
    # Deduct the cart item from Inventory
    for cart_item in cart: 
        filtered_data = []
        #each cart item lae inventory item ma loop bhayera globe inventory ma ghatauxa 
        for item in inventory:
            if int(item["ID"]) == int(cart_item["ID"]):
                filtered_data.append(item)
        item_qty = int(filtered_data[0]["QUANTITY"])
        cart_qty = int(cart_item["QUANTITY"])
        deducted_qty = item_qty - cart_qty
        filtered_data[0]["QUANTITY"] = deducted_qty
    return inventory
