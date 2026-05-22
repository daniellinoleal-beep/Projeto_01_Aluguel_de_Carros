import streamlit as st

# ---------------=====---------- SIEBAR
  
st.sidebar.image("logo.png")

carros = ["pagani", "Lamborghini", "Bugatti", "koenigsegg", "ferrari", "maserati", "Porsche"]
carro = st.sidebar.selectbox("Escolha seu carro", carros)

# ----------------------------- BODY
st.title("Omega Car")
st.image(f"{carro}.png")
st.write(f"você alugou o {carro}")

dias = st. text_input(f"Por quantos dias voce alugou o {carro}?")
km = st.text_input(f"Quantos km voce rodou com o {carro}?")

if carro == "pagani":
    diaria = 50000

elif carro == "Lamborghini":
    diaria = 26000

elif carro == "Bugatti":
    diaria = 180000

elif carro == "Koenigsegg":
    diaria = 130000

elif carro == "ferrari":
    diaria = 27000

elif carro == "maserati":
    diaria = 15000

elif carro == "Porsche":
    diaria = 12000

if st.button("Calcular"):
    dias = int(dias)
    km = float(km)
    
    total = (dias * diaria) + (km * 0.15)
    
    st.warning(f"0 total do aluguel a se pagar e R${total}.")