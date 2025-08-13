import streamlit as st

st.title('Sum calculator')
first_number = st.slider("Enter the first number", 0,10)
second_number = st.slider("Enter the second number", 0,10)
result = first_number + second_number
st.write(f"The sum of {first_number} and {second_number} is {result}")