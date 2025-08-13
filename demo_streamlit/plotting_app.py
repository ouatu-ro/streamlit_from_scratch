import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

@st.cache_data
def generate_random_array(size):
    arr = np.random.normal(1, 1, size=size)
    return arr

size = st.number_input("Chart size", 10, 200, 100)
if st.button("Regenerate plot"):
    generate_random_array.clear()
arr = generate_random_array(size)

fig, ax = plt.subplots()
ax.hist(arr, bins=20)

st.pyplot(fig)