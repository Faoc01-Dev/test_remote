import streamlit as st

st.title("Conversor de temperatura")
celsius = st.number_input("Grados Celsius")
fahrenheit = celsius * 9/5+32
st.write(f"{celsius} C son {fahrenheit} F")

print("Nuevo cambio para checkear como funciona Git")
print("Un cambio mas para ver comportamiento de Git")