"""P12 — Prediksi Kesulitan Keuangan"""
import streamlit as st
import numpy as np, pandas as pd, plotly.express as px
import core, hitung

core.set_page("P12 Prediksi Kesulitan Keuangan", "⚠")
df = core.muat_data()

st.markdown("""<div class="hero">
<span class="chip">Pertemuan 12</span><span class="chip">Sub-CPMK11</span><span class="chip">Bobot 3%</span>
<h2>Prediksi Kesulitan Keuangan</h2>
<p>Integrasi profetik: <b>Fathonah</b> — QS Al-Hasyr: 18</p>
</div>""", unsafe_allow_html=True)

tab_materi, tab_emiten, tab_sektor, tab_unduh = st.tabs(
    ["📖 Materi inti", "🔎 Analisis satu emiten", "🏭 Perbandingan antarsektor", "📥 Unduh hasil hitungan"])

with tab_materi:
    k1, k2 = st.columns([3, 2])
    with k1:
        st.markdown('''<div class="rumus"><b>1. Altman Z-Score</b><br>Z = 1.2X1 + 1.4X2 + 3.3X3 + 0.6X4 + 1.0X5. Z > 2.99 aman; < 1.81 distres.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>2. Springate S-Score</b><br>S = 1.03A + 3.07B + 0.66C + 0.40D. S < 0.862 prediksi gagal.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>3. Zmijewski X-Score</b><br>X = -4.3 - 4.5X1 + 5.7X2 - 0.004X3. X > 0 prediksi distres.</div>''', unsafe_allow_html=True)
    with k2:
        core.kotak_ayat(12, "Fathonah", "QS Al-Hasyr: 18",
            "...",
            "Hai orang-orang yang beriman, bertakwalah kepada Allah ...",
            "Model prediksi kesulitan keuangan adalah wujud fathonah.")
        st.markdown('''<div class="catatan"><b>Capaian pembelajaran</b><br>Sub-CPMK11: Mahasiswa mampu menjelaskan dan menerapkan konsep prediksi kesulitan keuangan.</div>''', unsafe_allow_html=True)

with tab_emiten:
    baris, d_emt = core.pemilih_emiten(df, "p12")
    if len(d_emt) > 0:
        _0, _1, _2 = st.columns(3)
        with _0: st.metric("Altman Z-Score", core.kali(d_emt["altman_z"].iloc[0]))
        with _1: st.metric("Springate S-Score", core.kali(d_emt["springate_s"].iloc[0]))
        with _2: st.metric("Zmijewski X-Score", core.kali(d_emt["zmijewski_x"].iloc[0]))
        r = d_emt.iloc[0]
        tbl = pd.DataFrame([{
            "Altman Z-Score": core.kali(r["altman_z"]),
            "Springate S-Score": core.kali(r["springate_s"]),
            "Zmijewski X-Score": core.kali(r["zmijewski_x"]),
        }]).T.reset_index()
        tbl.columns = ["Rasio", "Nilai"]
        st.dataframe(tbl, use_container_width=True, hide_index=True)

with tab_sektor:
    th_sek = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p12_th_sek")
    PILIHAN = {'Altman Z-Score': 'altman_z', 'Springate S-Score': 'springate_s', 'Zmijewski X-Score': 'zmijewski_x'}
    pilih = st.selectbox("Rasio", list(PILIHAN.keys()), key="p12_rasio_sek")
    agg = hitung.agregat_sektor(df, th_sek, PILIHAN[pilih])
    if len(agg) > 0:
        fig = px.bar(agg, y="Sektor", x="Median", orientation="h",
                     color="Median", color_continuous_scale="Blues")
        fig.update_layout(height=max(350, len(agg)*35), yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Data belum tersedia untuk tahun dan rasio ini.")

with tab_unduh:
    th_dl = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p12_th_dl")
    cols_dl = ["kode", "nama", "sektor"] + ['altman_z', 'springate_s', 'zmijewski_x']
    cols_exist = [c for c in cols_dl if c in df.columns]
    d_dl = df[df["tahun"] == th_dl][cols_exist].dropna(subset=[c for c in cols_exist if c not in ["kode","nama","sektor"]], how="all")
    buf = core.ke_excel({"P12 Prediksi_Kesulitan_K": d_dl})
    st.download_button("📥 Unduh Excel", buf, f"ALK_P12_Prediksi_Kesulitan_Keuangan.xlsx",
                       "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
