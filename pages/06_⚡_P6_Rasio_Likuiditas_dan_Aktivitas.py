"""P6 — Rasio Likuiditas dan Aktivitas"""
import streamlit as st
import numpy as np, pandas as pd, plotly.express as px
import core, hitung

core.set_page("P6 Rasio Likuiditas dan Aktivitas", "⚡")
df = core.muat_data()

st.markdown("""<div class="hero">
<span class="chip">Pertemuan 6</span><span class="chip">Sub-CPMK6</span><span class="chip">Bobot 3%</span>
<h2>Rasio Likuiditas dan Aktivitas</h2>
<p>Integrasi profetik: <b>Amanah</b> — QS Al-Isra: 29</p>
</div>""", unsafe_allow_html=True)

tab_materi, tab_emiten, tab_sektor, tab_unduh = st.tabs(
    ["📖 Materi inti", "🔎 Analisis satu emiten", "🏭 Perbandingan antarsektor", "📥 Unduh hasil hitungan"])

with tab_materi:
    k1, k2 = st.columns([3, 2])
    with k1:
        st.markdown('''<div class="rumus"><b>1. Rasio likuiditas</b><br>Mengukur kemampuan memenuhi kewajiban jangka pendek: rasio lancar, rasio cepat, rasio kas.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>2. Rasio aktivitas</b><br>Efisiensi penggunaan aset: perputaran piutang, persediaan, utang usaha, dan aset total.</div>''', unsafe_allow_html=True)
        st.markdown('''<div class="rumus"><b>3. Siklus kas</b><br>Hari piutang + hari persediaan - hari utang usaha. Makin pendek, makin efisien.</div>''', unsafe_allow_html=True)
    with k2:
        core.kotak_ayat(6, "Amanah", "QS Al-Isra: 29",
            "...",
            "Dan janganlah kamu jadikan tanganmu terbelenggu pada lehermu ...",
            "Menjaga likuiditas perusahaan adalah wujud amanah terhadap kewajiban.")
        st.markdown('''<div class="catatan"><b>Capaian pembelajaran</b><br>Sub-CPMK6: Mahasiswa mampu menjelaskan dan menerapkan konsep rasio likuiditas dan aktivitas.</div>''', unsafe_allow_html=True)

with tab_emiten:
    baris, d_emt = core.pemilih_emiten(df, "p6")
    if len(d_emt) > 0:
        _0, _1, _2 = st.columns(3)
        with _0: st.metric("Rasio Lancar", core.kali(d_emt["rasio_lancar"].iloc[0]))
        with _1: st.metric("Rasio Cepat", core.kali(d_emt["rasio_cepat"].iloc[0]))
        with _2: st.metric("Rasio Kas", core.kali(d_emt["rasio_kas"].iloc[0]))
        _0, _1, _2 = st.columns(3)
        with _0: st.metric("Perputaran Piutang", core.kali(d_emt["perputaran_piutang"].iloc[0]))
        with _1: st.metric("Hari Piutang", f"{d_emt["hari_piutang"].iloc[0]:.0f} hari")
        with _2: st.metric("Perputaran Persediaan", core.kali(d_emt["perputaran_persediaan"].iloc[0]))
        _0, _1, _2 = st.columns(3)
        with _0: st.metric("Hari Persediaan", f"{d_emt["hari_persediaan"].iloc[0]:.0f} hari")
        with _1: st.metric("Siklus Kas", f"{d_emt["siklus_kas"].iloc[0]:.0f} hari")
        with _2: st.metric("Perputaran Aset", core.kali(d_emt["perputaran_aset"].iloc[0]))
        r = d_emt.iloc[0]
        tbl = pd.DataFrame([{
            "Rasio Lancar": core.kali(r["rasio_lancar"]),
            "Rasio Cepat": core.kali(r["rasio_cepat"]),
            "Rasio Kas": core.kali(r["rasio_kas"]),
            "Perputaran Piutang": core.kali(r["perputaran_piutang"]),
            "Hari Piutang": f"{r["hari_piutang"]:.0f} hari",
            "Perputaran Persediaan": core.kali(r["perputaran_persediaan"]),
            "Hari Persediaan": f"{r["hari_persediaan"]:.0f} hari",
            "Siklus Kas": f"{r["siklus_kas"]:.0f} hari",
            "Perputaran Aset": core.kali(r["perputaran_aset"]),
        }]).T.reset_index()
        tbl.columns = ["Rasio", "Nilai"]
        st.dataframe(tbl, use_container_width=True, hide_index=True)

with tab_sektor:
    th_sek = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p6_th_sek")
    PILIHAN = {'Rasio Lancar': 'rasio_lancar', 'Rasio Cepat': 'rasio_cepat', 'Rasio Kas': 'rasio_kas', 'Perputaran Piutang': 'perputaran_piutang', 'Hari Piutang': 'hari_piutang', 'Perputaran Persediaan': 'perputaran_persediaan', 'Hari Persediaan': 'hari_persediaan', 'Siklus Kas': 'siklus_kas', 'Perputaran Aset': 'perputaran_aset'}
    pilih = st.selectbox("Rasio", list(PILIHAN.keys()), key="p6_rasio_sek")
    agg = hitung.agregat_sektor(df, th_sek, PILIHAN[pilih])
    if len(agg) > 0:
        fig = px.bar(agg, y="Sektor", x="Median", orientation="h",
                     color="Median", color_continuous_scale="Blues")
        fig.update_layout(height=max(350, len(agg)*35), yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Data belum tersedia untuk tahun dan rasio ini.")

with tab_unduh:
    th_dl = st.selectbox("Tahun", sorted(df["tahun"].dropna().unique(), reverse=True), key="p6_th_dl")
    cols_dl = ["kode", "nama", "sektor"] + ['rasio_lancar', 'rasio_cepat', 'rasio_kas', 'perputaran_piutang', 'hari_piutang', 'perputaran_persediaan', 'hari_persediaan', 'siklus_kas', 'perputaran_aset']
    cols_exist = [c for c in cols_dl if c in df.columns]
    d_dl = df[df["tahun"] == th_dl][cols_exist].dropna(subset=[c for c in cols_exist if c not in ["kode","nama","sektor"]], how="all")
    buf = core.ke_excel({"P6 Rasio_Likuiditas_dan": d_dl})
    st.download_button("📥 Unduh Excel", buf, f"ALK_P6_Rasio_Likuiditas_dan_Aktivitas.xlsx",
                       "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
