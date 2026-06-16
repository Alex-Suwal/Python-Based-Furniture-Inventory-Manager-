from datetime import datetime
from write import inventory_item_save, generate_invoice_purchase_sales, inventory_list_save, print_invoice

#Function to autenticate if items exist in inventory
def authenticate_id(inventory, item_id):
    return item_id in inventory

#Function the quantity of items in inventory
def authenticate_quantity(inventory, item_id, quantity):
    return quantity > 0 and quantity <= int(inventory[item_id][2])

#Function update inventory after item sales
def update_item_inventory(inventory, item_id, quantity):
    inventory[item_id][2] = str(int(inventory[item_id][2]) - quantity)

#Function for purchase of items from manufacturer
def purchase_from_companys(inventory):
    print("-------------------------------------------------------------------------------------------------------------------------")
    print("Enter the specification for purchasing from the manufacturer: ")
    print("-------------------------------------------------------------------------------------------------------------------------")
   
    purchases = []
    total_cost = 0

    while True:
        try:
            #User input of item ID, quantity,employee_name
            item_id = input("Enter the Item ID: ").strip()
            if not item_id.isdigit():
                raise ValueError("Item ID must be numeric.")
            quantity = int(input("Enter the Quantity: "))
            employee_name = input("Enter the name of the employee: ")
        except ValueError as e:
            print(f"Invalid input: {e}")
            continue
       
        if item_id in inventory:
            try:
                #Gets current quantity and price from inventory
                current_quantity = int(inventory[item_id][2])
                price_per_item = int(inventory[item_id][3].replace("$", ''))
            except ValueError:
                print("Error processing inventory data. Please check the inventory file.")
                continue

            if quantity > 0:
                #upadte inventory quantity and grand cost from purchase
                inventory[item_id][2] = str(current_quantity + quantity)
                item_total_cost = price_per_item * quantity
                total_cost += item_total_cost
                purchases.append([item_id, inventory[item_id][0], inventory[item_id][1], quantity, inventory[item_id][3], item_total_cost])
            else:
                print("Quantity must be greater than zero.")
                continue
        else:
            print(f"Item ID {item_id} does not exist in the stock.")
       
        try:
            #save the update in inventory
            inventory_item_save(inventory)
        except Exception as e:
            print(f"Error saving inventory: {e}")
            continue

        #Ask user if he/she wants to buy item from manufacturer
        add_more = input("Do you want to purchase another item? (Y/N): ").upper()
        if add_more == "N":
            print("Finalizing the invoice.")
            break
        elif add_more != "Y":
            print("Invalid input. Please enter 'Y' or 'N'.")
            continue

    #specification dictionary for invoice generation 
    specification = {
        'items': purchases,
        'employee_name': employee_name,
        'total': total_cost,
        'date_time': datetime.now()
    }
    try:
        #printthe generated invoice 
        generate_invoice_purchase_sales(specification, False)
        print_invoice(specification, False)  
    except Exception as e:
        print(f"Error generating or printing invoice: {e}")
   
    print("Inventory updated and invoice generated successfully.")

#Function for selling items to customers
def sales_consumer(inventory):
    print("-----------------------------------------------------------------------------------------------------------------------------")
    print("For Bill Generation you will have to enter your specification first: ")
    print("-----------------------------------------------------------------------------------------------------------------------------\n")
   
    try:
        #User input of customer details
        name = input("Please enter the name of the Customer: ")
        phone_number = int(input("Please enter the phone number of the Customer: "))
    except ValueError:
        print("Invalid input. Please re-enter the details.")
        return
   
    try:
        #save the current list
        inventory_list_save(inventory)
    except Exception as e:
        print(f"Error saving inventory list: {e}")
        return

    user_purchased_items = []
    while True:
        try:
            #User input of item ID and quantity to be sold
            validate_ID = input("Please Provide the ID of the Item you want to sell: ").strip()
            if not validate_ID.isdigit():
                raise ValueError("Item ID must be numeric.")
            user_quantity = int(input("Please Provide the number of quantity of the item you want to sell: "))
        except ValueError as e:
            print(f"Invalid input: {e}")
            continue

        #Item ID authentication
        if not authenticate_id(inventory, validate_ID):
            print("Invalid ID. Item not found.")
            continue
        #Item quantity authentication
        if not authenticate_quantity(inventory, validate_ID, user_quantity):
            print("Invalid quantity. Please re-enter the right quantity.")
            continue

        #Update the inventory post sales
        update_item_inventory(inventory, validate_ID, user_quantity)
        try:
            inventory_item_save(inventory)
        except Exception as e:
            print(f"Error saving updated inventory: {e}")
            continue
        # gets back item details from inventory
        item_data = inventory[validate_ID]
        try:
            manufacture_name = item_data[0]
            furniture_name = item_data[1]
            price_of_selected_item = int(item_data[3].replace("$", ''))
        except ValueError:
            print("Error processing item data. Please check the inventory file.")
            continue
        
        #Calculate of grand total price for purchased item
        total_price = price_of_selected_item * user_quantity
        user_purchased_items.append([
            validate_ID, manufacture_name, furniture_name, user_quantity, item_data[3], total_price
        ])
        
        #User verifaction to add shipping cost in yes/no
        shipping_cost_choice = input("Do you want shipping? (Y/N): ").upper()
        if shipping_cost_choice == "Y":
            shipping_cost = 500
        elif shipping_cost_choice == "N":
            shipping_cost = 0
        else:
            print("Invalid input. Please enter 'Y' or 'N'.")
            return
       
       #Calaculate total cost and VAT rate for 13%
        total = sum(item[5] for item in user_purchased_items)
        vat = total * 0.13
        total_with_vat = total + vat
        grand_total = total_with_vat + shipping_cost
        
        #specifaction for invoice generation
        specification = {
            'name': name,
            'phone_number': phone_number,
            'items': user_purchased_items,
            'total': total,
            'vat': vat,
            'total_with_vat': total_with_vat,
            'shipping_cost': shipping_cost,
            'grand_total': grand_total,
            'date_time': datetime.now()
        }

        #Ask user if he/she wants to add more items to the purchase
        add_more = input("Do you want to add another item to the purchase? (Y/N): ").upper()
        if add_more == "N":
            try:
                generate_invoice_purchase_sales(specification, True)
                print_invoice(specification, True)  
                print("Invoice generated successfully.")
            except Exception as e:
                print(f"Error generating or printing invoice: {e}")
            print("Exiting the system. Thank you for using the system!")
            return
        elif add_more != "Y":
            print("Invalid input. Please enter 'Y' or 'N'.")
            return
