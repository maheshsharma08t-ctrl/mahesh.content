menulist={"pizza":100, "burger":50, "koffe":50, "witch":60}
ordered_list={}
total=0

def menudisplay():
    for item in menulist.items():
        print(f"item :{item[0]} and price : {item[1]}")

def orderlist():
    global total

    ordered_item=input("enter your order:").lower()

    if ordered_item in menulist:
        ordered_quantity=int(input("enter quantity:"))

        if ordered_quantity>0:
            if ordered_item not in ordered_list:
                ordered_list[ordered_item]=ordered_quantity
            else:
                ordered_list[ordered_item]+=ordered_quantity

            total=0

            for item in ordered_list:
                total+=menulist[item]*ordered_list[item]

            print("ordered item--->",ordered_list)
            print("Total bill:",total)

        else:
            print("enter quantity again")
    else:
        print("order item which is in menu")

menudisplay()
orderlist()
orderlist()
