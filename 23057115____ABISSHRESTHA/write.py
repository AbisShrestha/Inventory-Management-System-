from datetime import datetime

# Save Inventory
def write_inventory(filename, data):
    header = ['ID', 'MANUFACTURER', 'ITEM', 'QUANTITY', 'COST']
    with open(filename, mode='w', newline='') as file:
        # ",".join(header) --> Create a String with List by joining with ","
        file.write(",".join(header) + "\n")
        for i in data:
            write_line = str(i['ID']) + "," + str(i['MANUFACTURER']) + "," + str(i['ITEM']) +","+str(i['QUANTITY']) +",$"+ str(i['COST']) +"\n"
            file.write(write_line)
            
# Save Invoice
def save_invoice(content):
    filename = "bill_output/"+datetime.now().strftime('%Y%m%d%H%M%S')+".txt"
    with open(filename, mode='w') as file:
        file.write(content)
    return filename