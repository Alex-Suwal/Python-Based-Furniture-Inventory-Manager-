
from operation import purchase_from_companys, sales_consumer
from read import scan_inventory

#Function to print welcome message with store contact
def welcomeBRJ():
    print("\n\n")
    print("\t \t \t \t \t \t  BRJ Furniture Store 🅑🅡🅙")
    print("\n")
    print("\t \t \t \t Teku, Kathmandu | Phone No: 9119111921 | Email:alexsuwal28@gmail.com")
    print("\n")
    print("-------------------------------------------------------------------------------------------------------------------------")
    print("\t \t \t \t Welcome to BRJ Furniture Store! this system will assist in billing  enjoy ≽ܫ≼")
    print("-------------------------------------------------------------------------------------------------------------------------")
    print("\n")

def main():
    #Welcome greeting function
    welcomeBRJ()
    
    #Scan inventory from the file
    inventory = scan_inventory()
    
    #Loop for taking user input and executing the operations accordingly.
    while True:
        print("-------------------------------------------------------------------------------------------")
        print("Given below are some of the options for you to carry out the needed operations in the system: ฅ^•ﻌ•^ฅ")
        print("-------------------------------------------------------------------------------------------")
        print("\nPress 1 to Sell the items to customer.")
        print("Press 2 to Purchase from Manufacturer.")
        print("Press 3 to Exit from the system.")
        print("\n-------------------------------------------------------------------------------------------\n")

        try:
            user_input = int(input("Enter the option to continue: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        #Sell item to customer
        if user_input == 1:
            sales_consumer(inventory)
        
        #Purchase item from manufacturer
        elif user_input == 2:
            purchase_from_companys(inventory)
        
        #Exit the system
        elif user_input == 3:
            print("Thank you for using the system, have a good day Admin!")
            break
        
        else:
            #invalid opyion case
            print("Your option does not seem to match our requirements. Please try again.")
            print("\n")

#Main function to start the program
if __name__ == "__main__":
    main()
