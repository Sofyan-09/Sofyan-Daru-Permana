import streamlit as st

st.title("Kalkulator Kubus")

sisi = st.number_input("Masukkan panjang sisi (cm):", min_value=0.0, step=1.0)

if sisi > 0:
    volume = sisi ** 3
    luas_permukaan = 6 * (sisi ** 2)
    keliling = 12 * sisi

    st.write(f"Volume: {volume} cm³")
    st.write(f"Luas Permukaan: {luas_permukaan} cm²")
    st.write(f"Keliling: {keliling} cm")

else:
    st.write("Isi dulu nilai sisinya.")
