"""P7 — Rasio Solvabilitas"""
import streamlit as st
import numpy as np, pandas as pd, plotly.express as px
import core, hitung

core.set_page("P7 Rasio Solvabilitas", "🏗")
df = core.muat_data()

st.markdown("""<div class="hero">
<span class="chip">Pertemuan 7</span><span class="chip">Sub-CPMK7</span><span class="chip">Bobot 3%</span>
<h2>Rasio Solvabilitas</h2>
<p>Integrasi profetik: <b>Amanah</b> — QS Al-Baqarah: 195</p>
</div>""", unsafe_allow_html=True)

tab_materi, tab_emiten, tab_sektor, tab_unduh = st.tabs(
    ["📖 Materi inti", "🔎 Analisis satu emiten", "🏭 Perbandingan antarsektor", "📥 Unduh hasil hitungan"])

with tab_materi:
    k1, k2 = st.columns([3, 2])
    with k1:
        st.markdown('''<div class="rumus"><b>1. DER</b><br>Total liabilitas / ekuitas. Makin tinggi, makin agresif pendanaan dari utang.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>2. DAR</b><br>Total liabilitas / total aset. Proporsi aset yang dibiayai utang.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>3. Equity multiplier</b><br>Total aset / ekuitas. Komponen Du Pont untuk mengukur leverage.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>4. Interest coverage</b><br>EBITDA / beban bunga. Kemampuan membayar bunga dari laba operasi.</div>''', unsafe_allow_html=True)
    with k2:
        core.kotak_ayat(7, "Amanah", "QS Al-Baqarah: 195",
            "...",
            "Dan belanjakanlah (harta bendamu) di jalan Allah ...",
            "Struktur modal yang sehat adalah amanah.")
        st.markdown('''<div class="catatan"><b>Capaian pembelajaran</b><br>Sub-CPMK7: Mahasiswa mampu menjelaskan dan menerapkan konsep rasio solvabilitas.</div>''', unsafe_allow_html=True)

with tab_emiten:
    baris, d_emt = core.pemilih_emiten(df, "p7")
    if len(d_emt) > 0:
        _0, _1, _2 = st.columns(3)
        with _0: st.metric("DER", core.kali(d_emt["der"].iloc[0]))
        with _1: st.metric("DAR", core.persen(d_emt["dar"].iloc[0]))
        with _2: st.metric("Equity Multiplier", core.kali(d_emt["equity_multiplier"].iloc[0]))
        _0, _1 = st.columns(2)
        with _0: st.metric("Interest Coverage", core.kali(d_emt["interest_coverage"].iloc[0]))
        with _1: st.metric("LT-DER", core.kali(d_emt["ltder"].iloc[0]))
        r = d_emt.iloc[0]
        tbl = pd.DataFrame([{
            "DER": core.kali(r["der"]),
            "DAR": core.persen(r["dar"]),
            "Equity Multiplier": core.kali(r["equity_multiplier"]),
            "Interest Coverage": core.kali(r["interest_coverage"]),
            "LT-DER": core.kali(r["ltder"]),
        }]).T.reset_index()
        tbl.columns = ["Rasio", "Nilai"]
        st.dataframe(tbl, use_container_width=True, hide_index=True)

with tab_sektor:
    th_sek = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p7_th_sek")
    PILIHAN = {'DER': 'der', 'DAR': 'dar', 'Equity Multiplier': 'equity_multiplier', 'Interest Coverage': 'interest_coverage', 'LT-DER': 'ltder'}
    pilih = st.selectbox("Rasio", list(PILIHAN.keys()), key="p7_rasio_sek")
    agg = hitung.agregat_sektor(df, th_sek, PILIHAN[pilih])
    if len(agg) > 0:
        fig = px.bar(agg, y="Sektor", x="Median", orientation="h",
                     color="Median", color_continuous_scale="Blues")
        fig.update_layout(height=max(350, len(agg)*35), yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Data belum tersedia untuk tahun dan rasio ini.")

with tab_unduh:
    th_dl = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p7_th_dl")
    cols_dl = ["kode", "nama", "sektor"] + ['der', 'dar', 'equity_multiplier', 'interest_coverage', 'ltder']
    cols_exist = [c for c in cols_dl if c in df.columns]
    d_dl = df[df["tahun"] == th_dl][cols_exist].dropna(subset=[c for c in cols_exist if c not in ["kode","nama","sektor"]], how="all")
    buf = core.ke_excel({"P7 Rasio_Solvabilitas": d_dl})
    st.download_button("📥 Unduh Excel", buf, f"ALK_P7_Rasio_Solvabilitas.xlsx",
                       "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
