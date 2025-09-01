# Import the required libraries
import streamlit as st
from datetime import date


# Function to check if a given year is a leap year
def check_leap_year(year):
    """
    Determines whether the given year is a leap year or not.
    Rules:
    - A year is a leap year if divisible by 4.
    - If divisible by 100, then it must also be divisible by 400.
    """
    if year % 4 == 0:  # Divisible by 4
        if year % 100 == 0:  # Century year
            if year % 400 == 0:  # Divisible by 400 → leap year
                return 1
            return 0  # Divisible by 100 but not by 400 → not leap year

        return 1  # Divisible by 4 but not 100 → leap year
    return 0  # Not divisible by 4 → not leap year


# Function to calculate and display the age
def calculate_age():
    leap_count = 0
    # Ask user to select their date of birth
    # min_value ensures no date earlier than Jan 1, 1900 can be selected
    bd_input = st.date_input("Select your date of Birth:", min_value=date(1900, 1, 1))

    # Get today's date
    current_date = date.today()

    # Count all leap years between birth year and current year
    for year in range(bd_input.year, current_date.year + 1):
        leap_count += check_leap_year(year)

    # Find the total difference between today and the birthdate
    difference = current_date - bd_input

    # Adjust the days: subtract leap days to standardize into 365-day years
    adjusted_days = difference.days - leap_count

    # Convert the total days difference into years (approximate)
    years = adjusted_days // 365

    # Remaining days after extracting full years
    days = adjusted_days % 365

    # Display the calculated age
    st.write(f"Your age is {years} year(s) and {days} day(s)")


# Call the function
calculate_age()
