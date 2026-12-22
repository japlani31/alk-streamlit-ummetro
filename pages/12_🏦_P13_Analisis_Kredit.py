"""P13 — Analisis Kredit"""
import streamlit as st
import numpy as np, pandas as pd, plotly.express as px
import core, hitung

core.set_page("P13 Analisis Kredit", "🏦")
df = core.muat_data()

st.markdown("""<div class="hero">
<span class="chip">Pertemuan 13</span><span class="chip">Sub-CPMK12</span><span class="chip">Bobot 3%</span>
<h2>Analisis Kredit</h2>
<p>Integrasi profetik: <b>Shiddiq</b> — QS Al-Hujurat: 6</p>
</div>""", unsafe_allow_html=True)

tab_materi, tab_emiten, tab_sektor, tab_unduh = st.tabs(
    ["📖 Materi inti", "🔎 Analisis satu emiten", "🏭 Perbandingan antarsektor", "📥 Unduh hasil hitungan"])

with tab_materi:
    k1, k2 = st.columns([3, 2])
    with k1:
        st.markdown('''<div class="rumus"><b>1. Debt service coverage</b><br>CFO / beban bunga. Kemampuan membayar kewajiban utang dari arus kas.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>2. CFO terhadap total utang</b><br>CFO / total liabilitas. Proporsi utang yang dapat dilunasi per tahun.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>3. Proyeksi laporan keuangan</b><br>Menggunakan asumsi pertumbuhan historis untuk memproyeksikan pendapatan masa depan.</div>''', unsafe_allow_html=True)
    with k2:
        core.kotak_ayat(13, "Shiddiq", "QS Al-Hujurat: 6",
            "...",
            "Hai orang-orang yang beriman, jika datang kepadamu orang fasik membawa suatu berita, maka periksalah ...",
            "Analisis kredit memerlukan kejujuran dan verifikasi data.")
        st.markdown('''<div class="catatan"><b>Capaian pembelajaran</b><br>Sub-CPMK12: Mahasiswa mampu menjelaskan dan menerapkan konsep analisis kredit.</div>''', unsafe_allow_html=True)

with tab_emiten:
    baris, d_emt = core.pemilih_emiten(df, "p13")
    if len(d_emt) > 0:
        _0, _1, _2 = st.columns(3)
        with _0: st.metric("Debt Service Coverage", core.kali(d_emt["debt_service_coverage"].iloc[0]))
        with _1: st.metric("CFO/Total Utang", core.persen(d_emt["cfo_terhadap_utang"].iloc[0]))
        with _2: st.metric("Interest Coverage", core.kali(d_emt["interest_coverage"].iloc[0]))
        _0 = st.columns(1)
        with _0: st.metric("DAR", core.persen(d_emt["dar"].iloc[0]))
        r = d_emt.iloc[0]
        tbl = pd.DataFrame([{
            "Debt Service Coverage": core.kali(r["debt_service_coverage"]),
            "CFO/Total Utang": core.persen(r["cfo_terhadap_utang"]),
            "Interest Coverage": core.kali(r["interest_coverage"]),
            "DAR": core.persen(r["dar"]),
        }]).T.reset_index()
        tbl.columns = ["Rasio", "Nilai"]
        st.dataframe(tbl, use_container_width=True, hide_index=True)

with tab_sektor:
    th_sek = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p13_th_sek")
    PILIHAN = {'Debt Service Coverage': 'debt_service_coverage', 'CFO/Total Utang': 'cfo_terhadap_utang', 'Interest Coverage': 'interest_coverage', 'DAR': 'dar'}
    pilih = st.selectbox("Rasio", list(PILIHAN.keys()), key="p13_rasio_sek")
    agg = hitung.agregat_sektor(df, th_sek, PILIHAN[pilih])
    if len(agg) > 0:
        fig = px.bar(agg, y="Sektor", x="Median", orientation="h",
                     color="Median", color_continuous_scale="Blues")
        fig.update_layout(height=max(350, len(agg)*35), yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Data belum tersedia untuk tahun dan rasio ini.")

with tab_unduh:
    th_dl = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p13_th_dl")
    cols_dl = ["kode", "nama", "sektor"] + ['debt_service_coverage', 'cfo_terhadap_utang', 'interest_coverage', 'dar']
    cols_exist = [c for c in cols_dl if c in df.columns]
    d_dl = df[df["tahun"] == th_dl][cols_exist].dropna(subset=[c for c in cols_exist if c not in ["kode","nama","sektor"]], how="all")
    buf = core.ke_excel({"P13 Analisis_Kredit": d_dl})
    st.download_button("📥 Unduh Excel", buf, f"ALK_P13_Analisis_Kredit.xlsx",
                       "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
