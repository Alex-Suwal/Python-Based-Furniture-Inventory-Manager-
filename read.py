def scan_inventory():
    #Set an empty dictionary to store inventory items
    inventory = {}
    #Read mode inventory file 
    with open("inventory.txt", "r") as file:
        for line in file:
            #Remove leading/trailing spaces and ignore empty line
            line = line.strip()
            if line:#if line is not empty
                parts = line.split(",")#split line into parts separated on commas
                item_id = parts[0].strip()#Takes ID as the first part
                item_features = [part.strip() for part in parts[1:]]#Other following parts as a feature
                inventory[item_id] = item_features#Add item ID and featuer in dictionary
    return inventory#return inventory
