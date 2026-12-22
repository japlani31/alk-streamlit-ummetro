"""P11 — Arus Kas Bebas dan EVA"""
import streamlit as st
import numpy as np, pandas as pd, plotly.express as px
import core, hitung

core.set_page("P11 Arus Kas Bebas dan EVA", "🌱")
df = core.muat_data()

st.markdown("""<div class="hero">
<span class="chip">Pertemuan 11</span><span class="chip">Sub-CPMK10</span><span class="chip">Bobot 3%</span>
<h2>Arus Kas Bebas dan EVA</h2>
<p>Integrasi profetik: <b>Fathonah</b> — QS Al-Baqarah: 261</p>
</div>""", unsafe_allow_html=True)

tab_materi, tab_emiten, tab_sektor, tab_unduh = st.tabs(
    ["📖 Materi inti", "🔎 Analisis satu emiten", "🏭 Perbandingan antarsektor", "📥 Unduh hasil hitungan"])

with tab_materi:
    k1, k2 = st.columns([3, 2])
    with k1:
        st.markdown('''<div class="rumus"><b>1. Free Cash Flow</b><br>CFO + capex (capex negatif). Kas tersedia setelah belanja modal.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>2. FCF terhadap ekuitas</b><br>FCF / rata-rata ekuitas. Kas bebas relatif terhadap modal sendiri.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>3. EVA</b><br>NOPAT - WACC x Invested Capital. Positif = menciptakan nilai.</div>''', unsafe_allow_html=True)
    with k2:
        core.kotak_ayat(11, "Fathonah", "QS Al-Baqarah: 261",
            "...",
            "Perumpamaan orang-orang yang menafkahkan hartanya di jalan Allah ...",
            "EVA mengukur nilai tambah dari investasi.")
        st.markdown('''<div class="catatan"><b>Capaian pembelajaran</b><br>Sub-CPMK10: Mahasiswa mampu menjelaskan dan menerapkan konsep arus kas bebas dan eva.</div>''', unsafe_allow_html=True)

with tab_emiten:
    baris, d_emt = core.pemilih_emiten(df, "p11")
    if len(d_emt) > 0:
        _0, _1, _2 = st.columns(3)
        with _0: st.metric("FCF", core.rp(d_emt["fcf"].iloc[0]))
        with _1: st.metric("FCF/Ekuitas", core.persen(d_emt["fcf_terhadap_equity"].iloc[0]))
        with _2: st.metric("EVA", core.rp(d_emt["eva"].iloc[0]))
        _0 = st.columns(1)
        with _0: st.metric("Invested Capital", core.rp(d_emt["invested_capital"].iloc[0]))
        r = d_emt.iloc[0]
        tbl = pd.DataFrame([{
            "FCF": core.rp(r["fcf"]),
            "FCF/Ekuitas": core.persen(r["fcf_terhadap_equity"]),
            "EVA": core.rp(r["eva"]),
            "Invested Capital": core.rp(r["invested_capital"]),
        }]).T.reset_index()
        tbl.columns = ["Rasio", "Nilai"]
        st.dataframe(tbl, use_container_width=True, hide_index=True)

with tab_sektor:
    th_sek = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p11_th_sek")
    PILIHAN = {'FCF': 'fcf', 'FCF/Ekuitas': 'fcf_terhadap_equity', 'EVA': 'eva', 'Invested Capital': 'invested_capital'}
    pilih = st.selectbox("Rasio", list(PILIHAN.keys()), key="p11_rasio_sek")
    agg = hitung.agregat_sektor(df, th_sek, PILIHAN[pilih])
    if len(agg) > 0:
        fig = px.bar(agg, y="Sektor", x="Median", orientation="h",
                     color="Median", color_continuous_scale="Blues")
        fig.update_layout(height=max(350, len(agg)*35), yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Data belum tersedia untuk tahun dan rasio ini.")

with tab_unduh:
    th_dl = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p11_th_dl")
    cols_dl = ["kode", "nama", "sektor"] + ['fcf', 'fcf_terhadap_equity', 'eva', 'invested_capital']
    cols_exist = [c for c in cols_dl if c in df.columns]
    d_dl = df[df["tahun"] == th_dl][cols_exist].dropna(subset=[c for c in cols_exist if c not in ["kode","nama","sektor"]], how="all")
    buf = core.ke_excel({"P11 Arus_Kas_Bebas_dan_E": d_dl})
    st.download_button("📥 Unduh Excel", buf, f"ALK_P11_Arus_Kas_Bebas_dan_EVA.xlsx",
                       "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
