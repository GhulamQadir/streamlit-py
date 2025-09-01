import streamlit as st


# Set the title of the Streamlit app (appears at the top of the page)
st.title("Language Picker Using Streamlit")

# Add a subheading under the main title
st.subheader("🌐 Select Your Favourite Programming Language")

# Create a dropdown (select box) where the user can choose one language
# The first argument is the label (text shown above the dropdown)
# 'options' is the list of items that will appear in the dropdown
select_box = st.selectbox(
    label="Select Languages: ", options=["JavaScript", "Python", "Java", "C++"]
)
# Display the result of what the user selected
st.write(f"You choosed {select_box}")
