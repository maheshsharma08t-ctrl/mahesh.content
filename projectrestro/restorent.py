menulist={'burger':50 , "pizza":100, "koffe":65,"witch":60}
orderlist={}
total=0
def menudisplay():

    for item  in menulist.items():
        print(f"menu item : {item[0]} and prices : {item[1]}")

def orderadd():

    user_item=input("enter your order:").lower()
    print("customer order : ",user_item)

    if user_item in menulist:
        quantity_item=int(input("enter quantity : "))
        print("customer order quantity : ",quantity_item)

        if(quantity_item>0):
            if user_item not in orderlist:
                orderlist[user_item]=quantity_item
                print(orderlist)
                
            else:
                orderlist[user_item]+=quantity_item
                print(orderlist)
        else:
             print("item not in menu")
    



   
orderadd()
orderadd()
#menudisplay()




