import streamlit as st

#Streamlit UI
st.title("Power Calculator")
st.write("Enter a number to cauculate its square and cube and fifth power")

#Get user input
n=st.number_input("Enter a number", value=1, step=1)

#Calculate powers
square=n**2
cube=n**3
fifth=n**5

#Display results
st.write(f"The square of {n} is {square}")
st.write(f"The cube of {n} is {cube}")
st.write(f"The fifth power of {n} is {fifth}")