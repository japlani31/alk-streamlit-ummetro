# -*- coding: utf-8 -*-
"""
Beranda aplikasi Analisa Laporan Keuangan (MNJ-ALK).
Prodi Sarjana Manajemen, FEB Universitas Muhammadiyah Metro.

Jalankan:  streamlit run app.py
"""
import streamlit as st

import core

core.set_page("Beranda", "📊")
df = core.muat_data()

st.markdown(f"""<div class="hero">
<span class="chip">MNJ-ALK</span><span class="chip">S1 Manajemen · Semester 5</span><span class="chip">3 SKS</span>
<h1>Analisa Laporan Keuangan</h1>
<p>Laboratorium hitung laporan keuangan emiten Bursa Efek Indonesia. Pilih emiten, lihat perhitungannya
langkah demi langkah, lalu bandingkan dengan sektornya. Dosen: {core.DOSEN}.</p>
</div>""", unsafe_allow_html=True)
st.write("")

n_emt, n_lap = df["kode"].nunique(), len(df)
n_sek = df.loc[df["sektor"] != "Belum terklasifikasi", "sektor"].nunique()
tahun = core.tahun_utama(df)
c = st.columns(4)
for col, angka, ket in [(c[0], f"{n_emt}", "Emiten BEI"), (c[1], f"{n_lap:,}".replace(",", "."), "Laporan tahunan"),
                        (c[2], f"{n_sek}", "Sektor IDX-IC"), (c[3], f"{min(tahun)}–{max(tahun)}", "Periode")]:
    col.markdown(f"""<div class="kartu" style="text-align:center"><div style="font-size:1.9rem;font-weight:800;
    color:#1d4ed8;font-family:'Space Grotesk'">{angka}</div><small>{ket}</small></div>""", unsafe_allow_html=True)

st.write("")
st.markdown("### Materi yang tersedia")

MATERI = [
    ("📋", 1, 1, "Kerangka dasar & tujuan pelaporan keuangan", "Amanah · QS Al Baqarah:282"),
    ("📊", 2, 2, "Laporan posisi keuangan & pengakuan unsurnya", "Shiddiq · QS Al Isra:35"),
    ("📈", 3, 3, "Laporan laba rugi & penghasilan komprehensif lain", "Fathonah · QS Al An'am:160"),
    ("💧", 4, 4, "Laporan arus kas, perubahan ekuitas & hubungan keempat laporan", "Amanah · QS Al Furqan:67"),
    ("📐", 5, 5, "Analisis perbandingan, tren & persentase per komponen", "Fathonah · QS Al Qamar:49"),
    ("⚡", 6, 6, "Rasio likuiditas & rasio aktivitas", "Amanah · QS Al Isra:29"),
    ("🏗", 7, 7, "Rasio solvabilitas & struktur modal", "Amanah · QS Al Baqarah:195"),
    ("💰", 9, 8, "Rasio profitabilitas & penguraian Du Pont", "Fathonah · QS Ibrahim:7"),
    ("🔍", 10, 9, "Kualitas laba & pengelolaan laba", "Shiddiq · QS Al Baqarah:42"),
    ("🌱", 11, 10, "Arus kas bebas & nilai tambah ekonomi (EVA)", "Fathonah · QS Al Baqarah:261"),
    ("⚠", 12, 11, "Model prediksi kesulitan keuangan", "Fathonah · QS Al Hasyr:18"),
    ("🏦", 13, 12, "Analisis kredit & proyeksi laporan keuangan", "Shiddiq · QS Al Hujurat:6"),
    ("💎", 14, 13, "Penilaian perusahaan", "Fathonah · QS Ali Imran:190-191"),
    ("🕌", 15, 14, "Laporan keuangan entitas syariah", "Tabligh · QS At Taubah:105"),
]

cols = st.columns(2)
for i, (emo, p, cpmk, judul, profetik) in enumerate(MATERI):
    cols[i % 2].markdown(
        f'<div class="kartu"><h4>{emo} P{p} · Sub-CPMK{cpmk}</h4>'
        f'<b>{judul}</b><br><small>Profetik: {profetik}</small></div>',
        unsafe_allow_html=True,
    )

st.write("")
st.markdown("### Cara memakai")
st.markdown("""
1. Buka halaman pertemuan di panel kiri.
2. Tab **Materi inti** berisi konsep dan rumus.
3. Tab **Analisis satu emiten**: pilih sektor, emiten, dan tahun. Semua hitungan tampil beserta grafiknya.
4. Tab **Perbandingan antarsektor**: lihat median tiap sektor untuk ukuran yang dipilih.
5. Tab **Unduh**: simpan hasil hitungan ke Excel untuk dicek ulang di lembar kerja.
""")
st.caption("Sumber data: laporan keuangan tahunan emiten BEI (data olahan). Klasifikasi sektor: IDX Industrial "
           "Classification (IDX-IC). Untuk keperluan pembelajaran, bukan rekomendasi investasi.")
