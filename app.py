import streamlit as st

# Judul Aplikasi
st.title("🧮 Konverter Satuan Emrianova")

# Pilihan Konversi
pilihan = st.selectbox("Pilih jenis konversi:", 
                       ["Panjang (Meter ke Cm)", "Suhu (Celcius ke Fahrenheit)", "Berat (Kg ke Gram)"])

# Input Nilai
nilai = st.number_input("Masukkan angka yang ingin dikonversi:", value=0.0)

# Logika Perhitungan
if st.button("Konversi Sekarang"):
    if pilihan == "Panjang (Meter ke Cm)":
        hasil = nilai * 100
        st.success(f"{nilai} Meter = {hasil} Centimeter")
        
    elif pilihan == "Suhu (Celcius ke Fahrenheit)":
        hasil = (nilai * 9/5) + 32
        st.success(f"{nilai} °C = {hasil} °F")
        
    elif pilihan == "Berat (Kg ke Gram)":
        hasil = nilai * 1000
        st.success(f"{nilai} Kg = {hasil} Gram")

# Catatan kaki
st.write("---")
st.write("Aplikasi sederhana buatan Emrianova.")

