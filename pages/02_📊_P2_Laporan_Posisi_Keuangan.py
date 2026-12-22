"""P2 — Laporan Posisi Keuangan"""
import streamlit as st
import numpy as np, pandas as pd, plotly.express as px
import core, hitung

core.set_page("P2 Laporan Posisi Keuangan", "📊")
df = core.muat_data()

st.markdown("""<div class="hero">
<span class="chip">Pertemuan 2</span><span class="chip">Sub-CPMK2</span><span class="chip">Bobot 2%</span>
<h2>Laporan Posisi Keuangan</h2>
<p>Integrasi profetik: <b>Shiddiq</b> — QS Al-Isra: 35</p>
</div>""", unsafe_allow_html=True)

tab_materi, tab_emiten, tab_sektor, tab_unduh = st.tabs(
    ["📖 Materi inti", "🔎 Analisis satu emiten", "🏭 Perbandingan antarsektor", "📥 Unduh hasil hitungan"])

with tab_materi:
    k1, k2 = st.columns([3, 2])
    with k1:
        st.markdown('''<div class="rumus"><b>1. Klasifikasi aset</b><br>Aset lancar dan aset tidak lancar. Aset lancar: kas, piutang, persediaan.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>2. Klasifikasi liabilitas</b><br>Liabilitas jangka pendek dan jangka panjang. Rumus: Aset = Liabilitas + Ekuitas.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>3. Pengakuan dan pengukuran</b><br>Aset diakui jika manfaat ekonomi masa depan kemungkinan besar mengalir dan dapat diukur andal (PSAK 1).</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>4. Neraca vertikal</b><br>Format vertikal lazim di Indonesia: Aset di atas, kemudian Liabilitas dan Ekuitas.</div>''', unsafe_allow_html=True)
    with k2:
        core.kotak_ayat(2, "Shiddiq", "QS Al-Isra: 35",
            "...",
            "Dan sempurnakanlah takaran apabila kamu menakar ...",
            "Pengakuan aset dan liabilitas harus dilakukan secara jujur.")
        st.markdown('''<div class="catatan"><b>Capaian pembelajaran</b><br>Sub-CPMK2: Mahasiswa mampu menjelaskan dan menerapkan konsep laporan posisi keuangan.</div>''', unsafe_allow_html=True)

with tab_emiten:
    baris, d_emt = core.pemilih_emiten(df, "p2")
    if len(d_emt) > 0:
        _0, _1, _2 = st.columns(3)
        with _0: st.metric("Kas/Aset", core.persen(d_emt["cs_cashneq"].iloc[0]))
        with _1: st.metric("Piutang/Aset", core.persen(d_emt["cs_ar"].iloc[0]))
        with _2: st.metric("Persediaan/Aset", core.persen(d_emt["cs_inventory"].iloc[0]))
        _0, _1 = st.columns(2)
        with _0: st.metric("Ekuitas/Aset", core.persen(d_emt["cs_equity"].iloc[0]))
        with _1: st.metric("Liabilitas/Aset", core.persen(d_emt["cs_liabilities"].iloc[0]))
        r = d_emt.iloc[0]
        tbl = pd.DataFrame([{
            "Kas/Aset": core.persen(r["cs_cashneq"]),
            "Piutang/Aset": core.persen(r["cs_ar"]),
            "Persediaan/Aset": core.persen(r["cs_inventory"]),
            "Ekuitas/Aset": core.persen(r["cs_equity"]),
            "Liabilitas/Aset": core.persen(r["cs_liabilities"]),
        }]).T.reset_index()
        tbl.columns = ["Rasio", "Nilai"]
        st.dataframe(tbl, use_container_width=True, hide_index=True)

with tab_sektor:
    th_sek = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p2_th_sek")
    PILIHAN = {'Kas/Aset': 'cs_cashneq', 'Piutang/Aset': 'cs_ar', 'Persediaan/Aset': 'cs_inventory', 'Ekuitas/Aset': 'cs_equity', 'Liabilitas/Aset': 'cs_liabilities'}
    pilih = st.selectbox("Rasio", list(PILIHAN.keys()), key="p2_rasio_sek")
    agg = hitung.agregat_sektor(df, th_sek, PILIHAN[pilih])
    if len(agg) > 0:
        fig = px.bar(agg, y="Sektor", x="Median", orientation="h",
                     color="Median", color_continuous_scale="Blues")
        fig.update_layout(height=max(350, len(agg)*35), yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Data belum tersedia untuk tahun dan rasio ini.")

with tab_unduh:
    th_dl = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p2_th_dl")
    cols_dl = ["kode", "nama", "sektor"] + ['cs_cashneq', 'cs_ar', 'cs_inventory', 'cs_equity', 'cs_liabilities']
    cols_exist = [c for c in cols_dl if c in df.columns]
    d_dl = df[df["tahun"] == th_dl][cols_exist].dropna(subset=[c for c in cols_exist if c not in ["kode","nama","sektor"]], how="all")
    buf = core.ke_excel({"P2 Laporan_Posisi_Keuan": d_dl})
    st.download_button("📥 Unduh Excel", buf, f"ALK_P2_Laporan_Posisi_Keuangan.xlsx",
                       "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
