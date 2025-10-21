import streamlit as st
import langchain_helper

st.title("Restaurant Name Generator")

cuisine = st.sidebar.selectbox(
    "Pick a Cuisine", ("Indian", "Italian", "Mexican", "Arabic", "American")
)


def generate_restaurant_name_and_items(cuisine):
    return {"restaurant_name": "Curry Delight", "menu_items": "samosa, paneer tikka"}


if cuisine:
    # Store the result of the function in a variable
    response = langchain_helper.generate_restaurant_name_and_items(cuisine)

    # Use the variable to access the generated restaurant name and menu items
    st.header(response["restaurant_name"].strip())
    menu_items = response["menu_items"].strip().split(",")
    st.write("**Menu Items**")  # Add closing double asterisks here for bold formatting

    for item in menu_items:
        st.write("-", item)
