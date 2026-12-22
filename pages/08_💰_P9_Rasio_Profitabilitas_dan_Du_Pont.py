"""P9 — Rasio Profitabilitas dan Du Pont"""
import streamlit as st
import numpy as np, pandas as pd, plotly.express as px
import core, hitung

core.set_page("P9 Rasio Profitabilitas dan Du Pont", "💰")
df = core.muat_data()

st.markdown("""<div class="hero">
<span class="chip">Pertemuan 9</span><span class="chip">Sub-CPMK8</span><span class="chip">Bobot 3%</span>
<h2>Rasio Profitabilitas dan Du Pont</h2>
<p>Integrasi profetik: <b>Fathonah</b> — QS Ibrahim: 7</p>
</div>""", unsafe_allow_html=True)

tab_materi, tab_emiten, tab_sektor, tab_unduh = st.tabs(
    ["📖 Materi inti", "🔎 Analisis satu emiten", "🏭 Perbandingan antarsektor", "📥 Unduh hasil hitungan"])

with tab_materi:
    k1, k2 = st.columns([3, 2])
    with k1:
        st.markdown('''<div class="rumus"><b>1. ROA</b><br>Laba bersih / rata-rata total aset. Efektivitas penggunaan seluruh aset.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>2. ROE</b><br>Laba bersih / rata-rata ekuitas. Tingkat pengembalian bagi pemegang saham.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>3. Analisis Du Pont</b><br>ROE = Marjin Bersih x Perputaran Aset x Equity Multiplier.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>4. ROIC</b><br>NOPAT / invested capital. Efisiensi penggunaan modal yang diinvestasikan.</div>''', unsafe_allow_html=True)
    with k2:
        core.kotak_ayat(9, "Fathonah", "QS Ibrahim: 7",
            "...",
            "Sesungguhnya jika kamu bersyukur, pasti Kami akan menambah kepadamu ...",
            "Profitabilitas yang baik mensyaratkan kecerdasan dalam mengelola sumber daya.")
        st.markdown('''<div class="catatan"><b>Capaian pembelajaran</b><br>Sub-CPMK8: Mahasiswa mampu menjelaskan dan menerapkan konsep rasio profitabilitas dan du pont.</div>''', unsafe_allow_html=True)

with tab_emiten:
    baris, d_emt = core.pemilih_emiten(df, "p9")
    if len(d_emt) > 0:
        _0, _1, _2 = st.columns(3)
        with _0: st.metric("ROA", core.persen(d_emt["roa"].iloc[0]))
        with _1: st.metric("ROE", core.persen(d_emt["roe"].iloc[0]))
        with _2: st.metric("ROIC", core.persen(d_emt["roic"].iloc[0]))
        _0, _1, _2 = st.columns(3)
        with _0: st.metric("Du Pont: Marjin", core.persen(d_emt["dupont_marjin"].iloc[0]))
        with _1: st.metric("Du Pont: Perputaran", core.kali(d_emt["dupont_perputaran"].iloc[0]))
        with _2: st.metric("Du Pont: Leverage", core.kali(d_emt["dupont_leverage"].iloc[0]))
        r = d_emt.iloc[0]
        tbl = pd.DataFrame([{
            "ROA": core.persen(r["roa"]),
            "ROE": core.persen(r["roe"]),
            "ROIC": core.persen(r["roic"]),
            "Du Pont: Marjin": core.persen(r["dupont_marjin"]),
            "Du Pont: Perputaran": core.kali(r["dupont_perputaran"]),
            "Du Pont: Leverage": core.kali(r["dupont_leverage"]),
        }]).T.reset_index()
        tbl.columns = ["Rasio", "Nilai"]
        st.dataframe(tbl, use_container_width=True, hide_index=True)

with tab_sektor:
    th_sek = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p9_th_sek")
    PILIHAN = {'ROA': 'roa', 'ROE': 'roe', 'ROIC': 'roic', 'Du Pont: Marjin': 'dupont_marjin', 'Du Pont: Perputaran': 'dupont_perputaran', 'Du Pont: Leverage': 'dupont_leverage'}
    pilih = st.selectbox("Rasio", list(PILIHAN.keys()), key="p9_rasio_sek")
    agg = hitung.agregat_sektor(df, th_sek, PILIHAN[pilih])
    if len(agg) > 0:
        fig = px.bar(agg, y="Sektor", x="Median", orientation="h",
                     color="Median", color_continuous_scale="Blues")
        fig.update_layout(height=max(350, len(agg)*35), yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Data belum tersedia untuk tahun dan rasio ini.")

with tab_unduh:
    th_dl = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p9_th_dl")
    cols_dl = ["kode", "nama", "sektor"] + ['roa', 'roe', 'roic', 'dupont_marjin', 'dupont_perputaran', 'dupont_leverage']
    cols_exist = [c for c in cols_dl if c in df.columns]
    d_dl = df[df["tahun"] == th_dl][cols_exist].dropna(subset=[c for c in cols_exist if c not in ["kode","nama","sektor"]], how="all")
    buf = core.ke_excel({"P9 Rasio_Profitabilitas": d_dl})
    st.download_button("📥 Unduh Excel", buf, f"ALK_P9_Rasio_Profitabilitas_dan_Du_Pont.xlsx",
                       "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
