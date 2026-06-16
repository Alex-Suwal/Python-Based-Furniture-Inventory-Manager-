def inventory_item_save(inventory):
    #Save the state of the inventory to inventory.txt   
    with open("inventory.txt", "w") as file:#Iterate over each item of inventory
        for key, values in inventory.items():#Write ID and its features in a comma separated line in the file
            file.write(f"{key},{','.join(values)}\n")

def inventory_list_save(inventory):
    #print the inventory list in the follwing format
    print("-------------------------------------------------------------------------------------------------------------------------")
    print("ID \tCompany Name          \t\tItem Name    Quantity\t Price")
    print("-------------------------------------------------------------------------------------------------------------------------")
    for key, values in inventory.items():
        print(f"{key}\t{values[0]:<35}{values[1]:<15}{values[2]:<10}{values[3]}")
    print("-------------------------------------------------------------------------------------------------------------------------")

def generate_invoice_purchase_sales(specification, consumer_purchase):
    """Generates txt invoice for purchase and sales in file"""
    #specification is a dictionary conatin detail of the trade it conatin items,cost.
    #consumer_purchase(Boolean) true if it is a consumer purchase,false otherwise purchase from manufacturer
    file_name = f"{'sale' if consumer_purchase else 'purchase'}_{specification['date_time'].strftime('%Y%m%d_%H%M%S')}.txt"
    with open(file_name, "w") as file:
        file.write("\n\t \t \t \t  BRJ Furniture Shop Invoice System  ")
        file.write("\n\t \t Teku, Kathmandu | Phone No: 9119111921 | Email:alexsuwal28@gmail.com")
        file.write("\n-------------------------------------------------------------------------")
        file.write("\nDetails of Individual and Trade:")
        file.write("\n-------------------------------------------------------------------------")
        if consumer_purchase:
            #coustomer_purchase details of customer
            file.write(f"\nCustomer Name: {specification['name']}")
            file.write(f"\nContact Number: {specification['phone_number']}")
        else:
            #manufacturer_purchase details of staff
            file.write(f"\nEmployee Name: {specification['employee_name']}")
        file.write(f"\nDate and Time: {specification['date_time']}")
        file.write("\n-------------------------------------------------------------------------")
        file.write("\nItem Details:")
        file.write("\nID \t Item Brand \t\t\t Item Name \tQuantity \t Price \t \t")
        file.write("\n-------------------------------------------------------------------------")
        file.write("\n")
        #Details of each trade od item with money
        for item_data in specification['items']:
            file.write(f"{item_data[0]}\t{item_data[1]:<25}{item_data[2]:<15}{item_data[3]:<10}{item_data[4]}\t\t${item_data[5]}\n")
        file.write("\n-------------------------------------------------------------------------")
        file.write(f"\nTotal Amount: ${specification['total']}")
        if consumer_purchase:
            file.write(f"\n13% VAT: ${specification['vat']}")
            file.write(f"\nTotal with 13% VAT: ${specification['total_with_vat']}")
            file.write(f"\nShipping Cost: ${specification['shipping_cost']}")
            file.write(f"\nGrand Total: ${specification['grand_total']}")
        file.write("\n-------------------------------------------------------------------------")

    """Print invoice information in the console and shell"""
    #specification is a dictionary conatin detail of the trade it conatin items,cost.
    #consumer_purchase(Boolean) true if it is a consumer purchase,false otherwise purchase from manufacturer
def print_invoice(specification, consumer_purchase):
    print("\n\t \t \t \t  BRJ Furniture Shop Invoice System  ")
    print("\t \t Teku, Kathmandu | Phone No: 9119111921 | Email:alexsuwal28@gmail.com")
    print("-------------------------------------------------------------------------")
    print("Details of Individual and Trade:")
    print("-------------------------------------------------------------------------")
    if consumer_purchase:
        print(f"\nCustomer Name: {specification['name']}")
        print(f"Contact Number: {specification['phone_number']}")
    else:
        print(f"\nEmployee Name: {specification['employee_name']}")
    print(f"Date and Time: {specification['date_time'].strftime('%Y-%m-%d %H:%M:%S')}")
    print("-------------------------------------------------------------------------")
    print("Item Details:")
    print("ID \t Item Brand \t\t\t Item Name \tQuantity \t Price \t ")
    print("-------------------------------------------------------------------------")
    for item_data in specification['items']:
        print(f"{item_data[0]}\t{item_data[1]:<25}{item_data[2]:<15}{item_data[3]:<10}{item_data[4]}\t\t${item_data[5]:.2f}")
    print("-------------------------------------------------------------------------")
    print(f"Total Amount: ${specification['total']:.2f}")
    if consumer_purchase:
        print(f"13% VAT: ${specification['vat']:.2f}")
        print(f"Total with 13% VAT: ${specification['total_with_vat']:.2f}")
        print(f"Shipping Cost: ${specification['shipping_cost']:.2f}")
        print(f"Grand Total: ${specification['grand_total']:.2f}")
    print("-------------------------------------------------------------------------")