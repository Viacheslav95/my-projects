import bl
from data import repo,repo1

def show_data(data):
    print(data)

def show_query(message):
    return input(f"{message}:\n")


def remove_item():
    """ This function that removes an item from the cart
    """
    name = show_query("Enter product id to remove from your cart:")
    res = bl.remove_item(name)  
    show_data(res)  
   
    
def show_all():
    """This function displays the entire product catalog
    """                      
    res = bl.show_all_items()
    return res

def add_my_cart():
    """This function adds an item to the cart
    """
    order_number = 10
    p_id = int(input("\nEnter the id : "))
    for d in repo:
        try:
            if d["id"] == p_id:
                print("\nId\tName\tAvailable\tPrice")
                print("=============================================================")
                print(f'{d["id"]}\t{d["Name"]}\t{d["Available"]}\t\t{d["Price"]}')
                order = '{d["id"]}\t{d["Name"]}\t{d["Available"]}\t\t{d["Price"]}'
                conform = input("\nDo you want to place this order to your cart : Y/N ")
                if conform == 'Y' or conform == 'y':
                    print("\nThe order successfully placed to your shopping cart: {}-id, {}-name {}-price".format(d["id"], d["Name"],d["Price"]))
                    repo1.append([d["id"], d["Name"],d["Price"]])
                    order_number += 1
                    print("Your order number is : ", order_number)
                    d["Available"] -= 1
                    break
                elif conform == 'N' or conform == 'n':
                    print("The order is not placed. You can carry on with you purchase. Happy shopping!!!!")
                    break
                else:
                    print("\nYou have entered wrong option. Please enter again\n")
                    conform = input("\nDo you want to place an order on the above shown product : Y/N ")
                    break
        except SyntaxError:
            print("Uncorrect")


def show_all_in_cart():
    """ The function allows you to see all the items in the cart
    """
    res = bl.get_all_items_in_cart()
    show_data(res)
    


def main_flow():

    while True:
        action = input("Choose some action:\n1.Add item to my shopping cart\n2.Remove item from my cart\n3.Show the entire catalog\n4.My shopping cart\n5.Exit\n")
        if not action.isdigit():
            print("Incorrect symbols")
            continue
        
        if len(action) !=1:
            print("Incorrect input")
            continue
        
        if action == '1':
            add_my_cart()
        elif action == '2':
            remove_item()
        elif action == '3':
            show_all()
        elif action == '4':
            show_all_in_cart()
        
        elif action == '5':
            break
        
        elif action not in range(1,6):
            print("Incorrect numbers")
            continue
        

