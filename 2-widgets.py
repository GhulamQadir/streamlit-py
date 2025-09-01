import streamlit as st

# Import date class from datetime module to work with dates
from datetime import date


# Set the title of the app
st.title("Widgets in Streamlit")


# Create a simple button
btn = st.button("Click me!")
# When the button is clicked, show a success message
if btn:
    st.success("Button Clicked!")

st.divider()  # 👈 Draws a horizontal rule

# Create two checkboxes
checkBox1 = st.checkbox("Option1")
checkBox2 = st.checkbox("Option2")

# Show a message depending on whether any checkbox is selected
if checkBox1 or checkBox2:
    st.success("Options Selected!")
else:
    st.warning("Please select atleast one option")

st.divider()  # 👈 Draws a horizontal rule

# Use markdown to add custom HTML text as a heading
# 'unsafe_allow_html=True' allows HTML rendering
st.markdown("<h3>Select File Type</h3>", unsafe_allow_html=True)
# Create a set of radio buttons for file type selection
radioBtn = st.radio("Pick One", ["csv", "xlsx", "pdf"])
# Display selected file type
st.write(f"Selected File Type: {radioBtn}")

st.divider()  # 👈 Draws a horizontal rule


# Add a slider widget (for years of experience)
# 'min_value' and 'max_value' set the range
# 'value' sets the default position of the slider
slider = st.slider(label="Years of Experience", min_value=0, max_value=15, value=3)
st.write(f"Experience level: {slider} years")

# A numeric input box (between 1 and 20)
number_input = st.number_input(label="Select any number", min_value=1, max_value=20)
st.write("Selected number: ", number_input)

st.divider()  # 👈 Draws a horizontal rule

# Text input for name
text_input = st.text_input("Enter your name")
# Button to verify name
check_btn = st.button("Verify")
# If button is pressed and the entered name is "abc"
# show error message
if check_btn and text_input == "abc":
    st.error("User is already registered")

st.divider()  # 👈 Draws a horizontal rule


# Date picker to select date of birth
date_input = st.date_input("Select your date of birth: ")
# Get today's date
current_date = date.today()
# Check if the selected date matches today's date
if date_input == current_date:
    st.write("Happy Birthday to YOU!")
    st.balloons()
else:
    st.write("Today is not your birthday")
