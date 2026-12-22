"""P5 — Analisis Perbandingan dan Tren"""
import streamlit as st
import numpy as np, pandas as pd, plotly.express as px
import core, hitung

core.set_page("P5 Analisis Perbandingan dan Tren", "📐")
df = core.muat_data()

st.markdown("""<div class="hero">
<span class="chip">Pertemuan 5</span><span class="chip">Sub-CPMK5</span><span class="chip">Bobot 2%</span>
<h2>Analisis Perbandingan dan Tren</h2>
<p>Integrasi profetik: <b>Fathonah</b> — QS Al-Qamar: 49</p>
</div>""", unsafe_allow_html=True)

tab_materi, tab_emiten, tab_sektor, tab_unduh = st.tabs(
    ["📖 Materi inti", "🔎 Analisis satu emiten", "🏭 Perbandingan antarsektor", "📥 Unduh hasil hitungan"])

with tab_materi:
    k1, k2 = st.columns([3, 2])
    with k1:
        st.markdown('''<div class="rumus"><b>1. Analisis horizontal (tren)</b><br>Membandingkan pos yang sama antarperiode untuk mengungkap arah kinerja.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>2. Analisis vertikal (common-size)</b><br>Setiap pos dinyatakan sebagai persentase basis: pendapatan (laba rugi) atau total aset (neraca).</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>3. Analisis persentase per komponen</b><br>Mengidentifikasi perubahan struktur biaya dan komposisi aset.</div>''', unsafe_allow_html=True)
    with k2:
        core.kotak_ayat(5, "Fathonah", "QS Al-Qamar: 49",
            "...",
            "Sesungguhnya Kami menciptakan segala sesuatu menurut ukuran.",
            "Analisis perbandingan menuntut kecerdasan dalam mengukur kinerja.")
        st.markdown('''<div class="catatan"><b>Capaian pembelajaran</b><br>Sub-CPMK5: Mahasiswa mampu menjelaskan dan menerapkan konsep analisis perbandingan dan tren.</div>''', unsafe_allow_html=True)

with tab_emiten:
    baris, d_emt = core.pemilih_emiten(df, "p5")
    if len(d_emt) > 0:
        _0, _1, _2 = st.columns(3)
        with _0: st.metric("HPP/Pendapatan", core.persen(d_emt["cs_cor"].iloc[0]))
        with _1: st.metric("Laba Kotor/Pendapatan", core.persen(d_emt["cs_gp"].iloc[0]))
        with _2: st.metric("Laba Usaha/Pendapatan", core.persen(d_emt["cs_opinc"].iloc[0]))
        _0, _1, _2 = st.columns(3)
        with _0: st.metric("Laba Bersih/Pendapatan", core.persen(d_emt["cs_netinc"].iloc[0]))
        with _1: st.metric("Pertumbuhan Pendapatan", core.persen(d_emt["delta_revenue"].iloc[0]))
        with _2: st.metric("Pertumbuhan Aset", core.persen(d_emt["delta_assets"].iloc[0]))
        r = d_emt.iloc[0]
        tbl = pd.DataFrame([{
            "HPP/Pendapatan": core.persen(r["cs_cor"]),
            "Laba Kotor/Pendapatan": core.persen(r["cs_gp"]),
            "Laba Usaha/Pendapatan": core.persen(r["cs_opinc"]),
            "Laba Bersih/Pendapatan": core.persen(r["cs_netinc"]),
            "Pertumbuhan Pendapatan": core.persen(r["delta_revenue"]),
            "Pertumbuhan Aset": core.persen(r["delta_assets"]),
        }]).T.reset_index()
        tbl.columns = ["Rasio", "Nilai"]
        st.dataframe(tbl, use_container_width=True, hide_index=True)

with tab_sektor:
    th_sek = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p5_th_sek")
    PILIHAN = {'HPP/Pendapatan': 'cs_cor', 'Laba Kotor/Pendapatan': 'cs_gp', 'Laba Usaha/Pendapatan': 'cs_opinc', 'Laba Bersih/Pendapatan': 'cs_netinc', 'Pertumbuhan Pendapatan': 'delta_revenue', 'Pertumbuhan Aset': 'delta_assets'}
    pilih = st.selectbox("Rasio", list(PILIHAN.keys()), key="p5_rasio_sek")
    agg = hitung.agregat_sektor(df, th_sek, PILIHAN[pilih])
    if len(agg) > 0:
        fig = px.bar(agg, y="Sektor", x="Median", orientation="h",
                     color="Median", color_continuous_scale="Blues")
        fig.update_layout(height=max(350, len(agg)*35), yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Data belum tersedia untuk tahun dan rasio ini.")

with tab_unduh:
    th_dl = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p5_th_dl")
    cols_dl = ["kode", "nama", "sektor"] + ['cs_cor', 'cs_gp', 'cs_opinc', 'cs_netinc', 'delta_revenue', 'delta_assets']
    cols_exist = [c for c in cols_dl if c in df.columns]
    d_dl = df[df["tahun"] == th_dl][cols_exist].dropna(subset=[c for c in cols_exist if c not in ["kode","nama","sektor"]], how="all")
    buf = core.ke_excel({"P5 Analisis_Perbandinga": d_dl})
    st.download_button("📥 Unduh Excel", buf, f"ALK_P5_Analisis_Perbandingan_dan_Tren.xlsx",
                       "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
