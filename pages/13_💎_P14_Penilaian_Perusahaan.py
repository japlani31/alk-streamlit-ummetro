"""P14 — Penilaian Perusahaan"""
import streamlit as st
import numpy as np, pandas as pd, plotly.express as px
import core, hitung

core.set_page("P14 Penilaian Perusahaan", "💎")
df = core.muat_data()

st.markdown("""<div class="hero">
<span class="chip">Pertemuan 14</span><span class="chip">Sub-CPMK13</span><span class="chip">Bobot 3%</span>
<h2>Penilaian Perusahaan</h2>
<p>Integrasi profetik: <b>Fathonah</b> — QS Ali Imran: 190-191</p>
</div>""", unsafe_allow_html=True)

tab_materi, tab_emiten, tab_sektor, tab_unduh = st.tabs(
    ["📖 Materi inti", "🔎 Analisis satu emiten", "🏭 Perbandingan antarsektor", "📥 Unduh hasil hitungan"])

with tab_materi:
    k1, k2 = st.columns([3, 2])
    with k1:
        st.markdown('''<div class="rumus"><b>1. PBV (proksi)</b><br>Aset / ekuitas sebagai proksi karena data harga pasar tidak tersedia.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>2. EV/EBITDA</b><br>Enterprise Value / EBITDA. Valuasi relatif mengabaikan struktur modal.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>3. Dividend yield</b><br>Dividen / ekuitas (proksi). Tingkat pengembalian dividen.</div>''', unsafe_allow_html=True)
    with k2:
        core.kotak_ayat(14, "Fathonah", "QS Ali Imran: 190-191",
            "...",
            "Sesungguhnya dalam penciptaan langit dan bumi ... terdapat tanda-tanda bagi orang-orang yang berakal.",
            "Penilaian perusahaan menuntut fathonah.")
        st.markdown('''<div class="catatan"><b>Capaian pembelajaran</b><br>Sub-CPMK13: Mahasiswa mampu menjelaskan dan menerapkan konsep penilaian perusahaan.</div>''', unsafe_allow_html=True)

with tab_emiten:
    baris, d_emt = core.pemilih_emiten(df, "p14")
    if len(d_emt) > 0:
        _0, _1, _2 = st.columns(3)
        with _0: st.metric("Aset/Ekuitas (proksi PBV)", core.kali(d_emt["pbv"].iloc[0]))
        with _1: st.metric("EV/EBITDA", core.kali(d_emt["ev_ebitda"].iloc[0]))
        with _2: st.metric("Dividend Yield (proksi)", core.persen(d_emt["dividend_yield"].iloc[0]))
        _0 = st.columns(1)
        with _0: st.metric("Enterprise Value", core.rp(d_emt["ev"].iloc[0]))
        r = d_emt.iloc[0]
        tbl = pd.DataFrame([{
            "Aset/Ekuitas (proksi PBV)": core.kali(r["pbv"]),
            "EV/EBITDA": core.kali(r["ev_ebitda"]),
            "Dividend Yield (proksi)": core.persen(r["dividend_yield"]),
            "Enterprise Value": core.rp(r["ev"]),
        }]).T.reset_index()
        tbl.columns = ["Rasio", "Nilai"]
        st.dataframe(tbl, use_container_width=True, hide_index=True)

with tab_sektor:
    th_sek = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p14_th_sek")
    PILIHAN = {'Aset/Ekuitas (proksi PBV)': 'pbv', 'EV/EBITDA': 'ev_ebitda', 'Dividend Yield (proksi)': 'dividend_yield', 'Enterprise Value': 'ev'}
    pilih = st.selectbox("Rasio", list(PILIHAN.keys()), key="p14_rasio_sek")
    agg = hitung.agregat_sektor(df, th_sek, PILIHAN[pilih])
    if len(agg) > 0:
        fig = px.bar(agg, y="Sektor", x="Median", orientation="h",
                     color="Median", color_continuous_scale="Blues")
        fig.update_layout(height=max(350, len(agg)*35), yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Data belum tersedia untuk tahun dan rasio ini.")

with tab_unduh:
    th_dl = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p14_th_dl")
    cols_dl = ["kode", "nama", "sektor"] + ['pbv', 'ev_ebitda', 'dividend_yield', 'ev']
    cols_exist = [c for c in cols_dl if c in df.columns]
    d_dl = df[df["tahun"] == th_dl][cols_exist].dropna(subset=[c for c in cols_exist if c not in ["kode","nama","sektor"]], how="all")
    buf = core.ke_excel({"P14 Penilaian_Perusahaan": d_dl})
    st.download_button("📥 Unduh Excel", buf, f"ALK_P14_Penilaian_Perusahaan.xlsx",
                       "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
