import streamlit as st

st.title("📘 Nilai Akhir Rente Postnumerando")
st.write("Aplikasi pembelajaran matematika keuangan")

R = st.number_input("Besar angsuran per periode (R)", value=0.0)
i_persen = st.number_input("Suku bunga per periode (%)", value=0.0)
n = st.number_input("Jumlah periode (n)", value=1, step=1)

if st.button("Hitung"):
    i = i_persen / 100
    if i > 0:
        faktor = ((1 + i) ** n - 1) / i
        S = R * faktor

        st.success(f"Nilai akhir rente (S) = {S:.2f}")

        st.subheader("Langkah Perhitungan")
        st.write(f"R = {R}")
        st.write(f"i = {i}")
        st.write(f"n = {n}")
        st.latex(r"S = R \times \frac{(1+i)^n - 1}{i}")
    else:
        st.error("Suku bunga harus lebih dari 0")
