import numpy as np
# STEP 1 create an ItemToPurchase class
class ItemToPurchase:
#initialize value using method and constructor
    def __init__(self):
        self.item_name = "none"
        self.item_price = 0
        self.item_quantity = 0
#method to calculate and display total cost
    def print_item_cost(self):
        total_cost = self.item_price * self.item_quantity
        print(f"{self.item_name} {self.item_quantity} @ ${self.item_price} = ${round(total_cost,2)}")
        return total_cost
#create a dictionary
    def dict_item(self):
        return {
            "name": self.item_name,
            "price": self.item_price,
            "quantity": self.item_quantity,
            "total":round(self.item_price * self.item_quantity, 2)
        }
# STEP 2 prompt user for two items and create two objects of the ItemToPurchase class
# set up conditions to force user to give a positive valid float for item price
def valid_float(entry):
    while True:
        try:
            entry = float(input(entry))
            if entry < 0:
                print("Please enter a positive number. It can include decimals in the format XX.XX")
                continue
            return entry
        except ValueError:
            print("Invalid entry. The entry must be a number and can include decimals in the format XX.XX")
# set up conditions to force user to a positive whole number for the quantity
def valid_int(entry):
    while True:
        try:
            entry = int(input(entry))
            if entry < 0:
                print("Please enter a positive number.")
                continue
            return entry
        except ValueError:
            print("Invalid entry. The entry must be a whole number.")

def item_prompt():
    items = []
    item_dict=[]
    num_items = 2
#prompt user for both items data
    for i in range(1, num_items+1):
        print(f"Item {i}")
        item = ItemToPurchase()
        item.item_name=input("Enter the item name please: ")
        item.item_price=valid_float("Enter the item price please: ")
        item.item_quantity=valid_int("Enter the item quantity please: ")
        items.append(item)
        item_dictionary=item.dict_item()
        item_dict.append(item_dictionary)
#calculate and display totals
    print("TOTAL COST")
    totals=[]
    for item in items:
        item_total=item.print_item_cost()
        totals.append(item_total)
    total_vector=np.array(totals)
    total_cost=np.sum(total_vector)
    print(f"Total cost = ${total_cost}")
#display dictionary of items
    print("Items stored in dictionary: ")
    for idx, d in enumerate(item_dict, start=1):
        print(f"Item {idx} -", d)

#run program to prompt user for 2 item's data and calculate and display total cost
item_prompt()





