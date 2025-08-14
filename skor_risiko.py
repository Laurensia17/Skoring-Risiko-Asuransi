import streamlit as st
import pandas as pd

st.set_page_config(page_title="Risk Scoring - Insurance", layout="centered")

st.title("🛡️ Insurance Risk Scoring App")

st.markdown("Masukkan informasi berikut untuk menghitung skor risiko asuransi:")

# Input data
age = st.slider("Usia", min_value=18, max_value=80, value=30)
smoking = st.selectbox("Apakah Anda Merokok?", ["Ya", "Tidak"])
bmi = st.number_input("BMI (Body Mass Index)", min_value=10.0, max_value=50.0, value=22.5)
job_type = st.selectbox("Jenis Pekerjaan", ["Kantoran", "Lapang", "Bekerja dari rumah", "Freelance"])
health_history = st.selectbox("Riwayat Penyakit Keluarga", ["Tidak Ada", "Hipertensi", "Jantung", "Diabetes", "Lainnya"])

# Fungsi scoring sederhana (bisa diganti dengan model ML)
def calculate_risk_score(age, smoking, bmi, job_type, health_history):
    score = 0

    # Usia
    if age > 50:
        score += 2
    elif age > 35:
        score += 1

    # Merokok
    if smoking == "Ya":
        score += 3

    # BMI
    if bmi > 30:
        score += 2
    elif bmi > 25:
        score += 1

    # Jenis pekerjaan
    if job_type == "Lapang":
        score += 2
    elif job_type == "Freelance":
        score += 1

    # Riwayat Kesehatan
    if health_history != "Tidak Ada":
        score += 2

    return score

if st.button("Hitung Skor Risiko"):
    risk_score = calculate_risk_score(age, smoking, bmi, job_type, health_history)

    st.subheader("📊 Hasil Perhitungan:")
    st.write(f"Skor Risiko Anda: **{risk_score}**")

    if risk_score <= 3:
        st.success("✅ Risiko Rendah - Premi kemungkinan lebih murah.")
    elif risk_score <= 6:
        st.warning("⚠️ Risiko Sedang - Premi kemungkinan standar.")
    else:
        st.error("❌ Risiko Tinggi - Premi kemungkinan lebih mahal atau perlu evaluasi lanjutan.")

