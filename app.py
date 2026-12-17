import streamlit as st

st.title("Conversor de temperatura")
celsius = st.number_input("Grados Celsius")
fahrenheit = celsius * 9/5+32
st.write(f"{celsius} C son {fahrenheit} F")

# cambio de celsius a kelvin
print("Nuevo cambio para validar manejo de ramas, cambio de celsius a kelvin")
print("Se añaden nuevas funcionalidades, cambio de celsius a kelvin")