
import streamlit as st

menulist = {
    'burger': 50,
    'pizza': 100,
    'koffe': 65,
    'witch': 60
}

if "orderlist" not in st.session_state:
    st.session_state.orderlist = {}

orderlist = st.session_state.orderlist

st.title("Restaurant Management System")

st.subheader("Menu")

for item in menulist.items():
    st.write(f"{item[0]} : ₹{item[1]}")

st.divider()

st.subheader("Place Your Order")

user_item = st.selectbox("Select your food", menulist.keys())

quantity_item = st.number_input(
    "Enter quantity",
    min_value=1,
    step=1
)

if st.button("Add to Cart"):

    if user_item not in orderlist:
        orderlist[user_item] = quantity_item

    else:
        orderlist[user_item] += quantity_item

    st.success("Item added to cart!")

st.divider()

st.subheader("Your Cart")

total = 0

for item in orderlist.items():

    st.write(f"{item[0]} x {item[1]}")

    total += menulist[item[0]] * item[1]

st.write("Total Amount: ₹", total)

if st.button("Place Order"):

    if len(orderlist) > 0:

        st.success("Your order has been placed!")

        st.write("Final Bill: ₹", total)

        st.session_state.orderlist = {}

    else:
        st.warning("Your cart is empty!")
