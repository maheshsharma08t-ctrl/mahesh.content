
import streamlit as st

menulist = {"pizza": 100, "burger": 50, "koffe": 50, "witch": 60}
ordered_list = {}

if "ordered_list" not in st.session_state:
    st.session_state.ordered_list = {}

if "total" not in st.session_state:
    st.session_state.total = 0


def menudisplay():
    st.subheader("Menu")

    for item in menulist.items():
        st.write(f"{item[0]} : ₹{item[1]}")


def orderlist():
    ordered_item = st.selectbox("Enter your order:", menulist.keys())

    ordered_quantity = st.number_input(
        "Enter quantity:",
        min_value=1,
        step=1
    )

    if st.button("Add Order"):

        if ordered_item not in st.session_state.ordered_list:
            st.session_state.ordered_list[ordered_item] = ordered_quantity
        else:
            st.session_state.ordered_list[ordered_item] += ordered_quantity

        st.session_state.total = 0

        for item in st.session_state.ordered_list:
            st.session_state.total += (
                menulist[item] * st.session_state.ordered_list[item]
            )

        st.success("Order Added!")


st.title("Restaurant Ordering System")

menudisplay()

st.divider()

orderlist()

st.subheader("Your Ordered Items")

st.write(st.session_state.ordered_list)

st.subheader("Total Bill")

st.write(f"₹{st.session_state.total}")
