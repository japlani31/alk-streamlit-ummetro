"""P10 — Kualitas Laba"""
import streamlit as st
import numpy as np, pandas as pd, plotly.express as px
import core, hitung

core.set_page("P10 Kualitas Laba", "🔍")
df = core.muat_data()

st.markdown("""<div class="hero">
<span class="chip">Pertemuan 10</span><span class="chip">Sub-CPMK9</span><span class="chip">Bobot 3%</span>
<h2>Kualitas Laba</h2>
<p>Integrasi profetik: <b>Shiddiq</b> — QS Al-Baqarah: 42</p>
</div>""", unsafe_allow_html=True)

tab_materi, tab_emiten, tab_sektor, tab_unduh = st.tabs(
    ["📖 Materi inti", "🔎 Analisis satu emiten", "🏭 Perbandingan antarsektor", "📥 Unduh hasil hitungan"])

with tab_materi:
    k1, k2 = st.columns([3, 2])
    with k1:
        st.markdown('''<div class="rumus"><b>1. CFO terhadap laba bersih</b><br>Rasio arus kas operasi / laba bersih. Idealnya > 1.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>2. Rasio akrual</b><br>Akrual / rata-rata aset. Akrual tinggi = laba kurang berkualitas.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>3. Laba berulang vs tidak berulang</b><br>Laba dari operasi inti (berulang) lebih berkualitas.</div>''', unsafe_allow_html=True)
    with k2:
        core.kotak_ayat(10, "Shiddiq", "QS Al-Baqarah: 42",
            "...",
            "Dan janganlah kamu campur adukkan yang hak dengan yang batil ...",
            "Kualitas laba menuntut kejujuran.")
        st.markdown('''<div class="catatan"><b>Capaian pembelajaran</b><br>Sub-CPMK9: Mahasiswa mampu menjelaskan dan menerapkan konsep kualitas laba.</div>''', unsafe_allow_html=True)

with tab_emiten:
    baris, d_emt = core.pemilih_emiten(df, "p10")
    if len(d_emt) > 0:
        _0, _1, _2 = st.columns(3)
        with _0: st.metric("CFO/|Laba Bersih|", core.kali(d_emt["kualitas_laba"].iloc[0]))
        with _1: st.metric("CFO/Laba Bersih", core.kali(d_emt["cfo_terhadap_laba"].iloc[0]))
        with _2: st.metric("Rasio Akrual", core.persen(d_emt["rasio_akrual"].iloc[0]))
        _0 = st.columns(1)
        with _0: st.metric("Rasio Laba Berulang", core.persen(d_emt["rasio_laba_berulang"].iloc[0]))
        r = d_emt.iloc[0]
        tbl = pd.DataFrame([{
            "CFO/|Laba Bersih|": core.kali(r["kualitas_laba"]),
            "CFO/Laba Bersih": core.kali(r["cfo_terhadap_laba"]),
            "Rasio Akrual": core.persen(r["rasio_akrual"]),
            "Rasio Laba Berulang": core.persen(r["rasio_laba_berulang"]),
        }]).T.reset_index()
        tbl.columns = ["Rasio", "Nilai"]
        st.dataframe(tbl, use_container_width=True, hide_index=True)

with tab_sektor:
    th_sek = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p10_th_sek")
    PILIHAN = {'CFO/|Laba Bersih|': 'kualitas_laba', 'CFO/Laba Bersih': 'cfo_terhadap_laba', 'Rasio Akrual': 'rasio_akrual', 'Rasio Laba Berulang': 'rasio_laba_berulang'}
    pilih = st.selectbox("Rasio", list(PILIHAN.keys()), key="p10_rasio_sek")
    agg = hitung.agregat_sektor(df, th_sek, PILIHAN[pilih])
    if len(agg) > 0:
        fig = px.bar(agg, y="Sektor", x="Median", orientation="h",
                     color="Median", color_continuous_scale="Blues")
        fig.update_layout(height=max(350, len(agg)*35), yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Data belum tersedia untuk tahun dan rasio ini.")

with tab_unduh:
    th_dl = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p10_th_dl")
    cols_dl = ["kode", "nama", "sektor"] + ['kualitas_laba', 'cfo_terhadap_laba', 'rasio_akrual', 'rasio_laba_berulang']
    cols_exist = [c for c in cols_dl if c in df.columns]
    d_dl = df[df["tahun"] == th_dl][cols_exist].dropna(subset=[c for c in cols_exist if c not in ["kode","nama","sektor"]], how="all")
    buf = core.ke_excel({"P10 Kualitas_Laba": d_dl})
    st.download_button("📥 Unduh Excel", buf, f"ALK_P10_Kualitas_Laba.xlsx",
                       "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
