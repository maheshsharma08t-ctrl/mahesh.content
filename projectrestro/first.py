
import streamlit as st

menulist = {'burger':50, "pizza":100, "koffe":65, "witch":60}
orderlist = {}

def menudisplay():

    for item in menulist.items():
        st.write(f"menu item : {item[0]} and prices : {item[1]}")


def orderadd():

    user_item = st.selectbox("Enter your order:", menulist.keys())

    quantity_item = st.number_input("Enter quantity:", min_value=1, step=1)

    if st.button("Add Order"):

        if user_item in menulist:

            if user_item not in orderlist:
                orderlist[user_item] = quantity_item

            else:
                orderlist[user_item] += quantity_item

            st.write(orderlist)


menudisplay()
orderadd()
