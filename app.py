# Import the magic wand
import streamlit as st

# ---------------------------------
# 1. The Title (The restaurant sign)
# ---------------------------------
st.title('My First Python Service Platform!')
st.header('Service 1: Text Case Converter')
st.write('Input some text and choose what you want to do.')

# ---------------------------------
# 2. Get user input (The order)
# ---------------------------------
# Create a text area for user input
user_input = st.text_area('Enter your text here:', 'Hello Streamlit!')


# ---------------------------------
# 3. Define the services (The kitchen logic)
# ---------------------------------

# This function (service) makes text uppercase
def convert_to_uppercase(text):
    return text.upper()


# This function (service) makes text lowercase
def convert_to_lowercase(text):
    return text.lower()


# ---------------------------------
# 4. Create the service buttons (The "Order" buttons)
# ---------------------------------

# We use columns to make the buttons side-by-side
col1, col2 = st.columns(2)

with col1:
    if st.button('Convert to Uppercase'):
        # If this button is clicked...
        # Run the service (cook the dish)
        processed_text = convert_to_uppercase(user_input)

        # Display the result (serve the dish)
        st.subheader('Result:')
        st.success(processed_text)  # st.success gives it a nice green box

with col2:
    if st.button('Convert to Lowercase'):
        # If this button is clicked...
        processed_text = convert_to_lowercase(user_input)

        # Display the result
        st.subheader('Result:')
        st.info(processed_text)  # st.info gives it a blue box
