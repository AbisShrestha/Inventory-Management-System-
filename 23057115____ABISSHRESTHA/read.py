def read_inventory(file_name):
    # Empty List, To add individual items from stock file to this variable
    items = []
    # File Read
    with open(file_name, mode='r', newline='') as file:
        # file.readlines() returns the array of list from the file
        # [1:] Array Slicing; Starting with Second Index (First Index has Header/Column name)
        # Using loop in array/list
        for line in file.readlines()[1:]:
            # line.split() breaks the row based on "," for individual item value
            line_split = line.split(",") # Returns array
            # Create an Item Dict
            item = {
                'ID': line_split[0],
                'MANUFACTURER': line_split[1],
                'ITEM': line_split[2],
                'QUANTITY': line_split[3],
                # "$400" --> "400"
                # Replace the line break character
                'COST': line_split[4].replace("$", "").replace("\n", "")
            }
            # Add item to the items list
            items.append(item)
    return items
