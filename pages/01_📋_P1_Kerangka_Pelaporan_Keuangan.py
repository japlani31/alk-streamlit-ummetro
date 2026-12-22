"""P1 — Kerangka Pelaporan Keuangan"""
import streamlit as st
import numpy as np, pandas as pd, plotly.express as px
import core, hitung

core.set_page("P1 Kerangka Pelaporan Keuangan", "📋")
df = core.muat_data()

st.markdown("""<div class="hero">
<span class="chip">Pertemuan 1</span><span class="chip">Sub-CPMK1</span><span class="chip">Bobot 2%</span>
<h2>Kerangka Pelaporan Keuangan</h2>
<p>Integrasi profetik: <b>Amanah</b> — QS Al-Baqarah: 282</p>
</div>""", unsafe_allow_html=True)

tab_materi, = st.tabs(["📖 Materi inti"])

with tab_materi:
    k1, k2 = st.columns([3, 2])
    with k1:
        st.markdown('''<div class="rumus"><b>1. Tujuan pelaporan keuangan</b><br>Menyediakan informasi keuangan yang berguna bagi investor, kreditur, dan pengguna lainnya (Subramanyam, 2022).</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>2. Kerangka konseptual</b><br>Relevansi dan representasi tepat sebagai karakteristik kualitatif fundamental (IASB Conceptual Framework).</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>3. Standar akuntansi di Indonesia</b><br>SAK (IAI, 2024) mengacu pada IFRS. Emiten BEI wajib menyusun laporan sesuai PSAK/ISAK.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>4. Komponen laporan keuangan</b><br>Posisi Keuangan, Laba Rugi dan OCI, Perubahan Ekuitas, Arus Kas, dan Catatan atas Laporan Keuangan.</div>''', unsafe_allow_html=True)
    with k2:
        core.kotak_ayat(1, "Amanah", "QS Al-Baqarah: 282",
            "...",
            "Hai orang-orang yang beriman, apabila kamu bermuamalah ...",
            "Pelaporan keuangan adalah bentuk amanah pencatatan transaksi yang akurat.")
        st.markdown('''<div class="catatan"><b>Capaian pembelajaran</b><br>Sub-CPMK1: Mahasiswa mampu menjelaskan dan menerapkan konsep kerangka pelaporan keuangan.</div>''', unsafe_allow_html=True)
