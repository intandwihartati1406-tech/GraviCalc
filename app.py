import streamlit as st
import pandas as pd

from database import DATABASE_ANALIT
from calculator import hitung_gravimetri
from statistik import hitung_statistik, hitung_error
from interpretation import buat_interpretasi


# =====================================
# 1. PENGATURAN HALAMAN
# =====================================

st.set_page_config(
    page_title="GraviCalc",
    page_icon="⚗️",
    layout="wide"
)

st.title("⚗️ GraviCalc")
st.subheader("Gravimetric Analysis Calculator")

st.write(
    "Aplikasi untuk menghitung kadar analit "
    "berdasarkan massa endapan dalam analisis gravimetri."
)

st.divider()


# =====================================
# 2. PILIH ANALIT
# =====================================

st.header("1. Pilih Analit")

pilihan_analit = st.selectbox(
    "Pilih analit yang akan dianalisis:",
    options=list(DATABASE_ANALIT.keys()),
    format_func=lambda x: (
        DATABASE_ANALIT[x]["nama"] + " (" + x + ")"
    )
)

data_analit = DATABASE_ANALIT[pilihan_analit]

st.info(
    f"Analit: {data_analit['nama']} | "
    f"Endapan: {data_analit['endapan']}"
)


# =====================================
# 3. PENGATURAN PENGUKURAN
# =====================================

st.header("2. Pengaturan Pengukuran")

jumlah_ulangan = st.radio(
    "Pilih jumlah pengukuran:",
    options=[2, 3],
    format_func=lambda x: (
        "Duplo (2 kali)" if x == 2
        else "Triplo (3 kali)"
    ),
    horizontal=True
)

kadar_teoritis = st.number_input(
    "Masukkan kadar teoritis (%)",
    min_value=0.0001,
    value=10.0,
    step=0.1,
    format="%.4f"
)


# =====================================
# 4. INPUT DATA EKSPERIMEN
# =====================================

st.header("3. Input Data Eksperimen")

st.caption(
    "Masukkan massa dalam gram (g). "
    "Gunakan massa endapan bersih setelah "
    "dikurangi massa wadah kosong."
)

with st.form("form_gravimetri"):

    hasil_input = []

    for i in range(jumlah_ulangan):

        st.subheader(f"Pengukuran ke-{i + 1}")

        kolom1, kolom2 = st.columns(2)

        with kolom1:
            massa_sampel = st.number_input(
                f"Massa sampel (g) - Ulangan {i + 1}",
                min_value=0.0,
                value=0.5000,
                step=0.0001,
                format="%.4f",
                key=f"sampel_{i}"
            )

        with kolom2:
            massa_endapan = st.number_input(
                f"Massa endapan (g) - Ulangan {i + 1}",
                min_value=0.0,
                value=0.2870,
                step=0.0001,
                format="%.4f",
                key=f"endapan_{i}"
            )

        hasil_input.append(
            (massa_sampel, massa_endapan)
        )

    tombol_hitung = st.form_submit_button(
        "Hitung Analisis Gravimetri",
        type="primary",
        use_container_width=True
    )


# =====================================
# 5. PROSES PERHITUNGAN
# =====================================

if tombol_hitung:

    try:

        data_hasil = []

        for i, (massa_sampel, massa_endapan) in enumerate(
            hasil_input
        ):

            hasil = hitung_gravimetri(
                massa_sampel,
                massa_endapan,
                data_analit
            )

            data_hasil.append({
                "Ulangan": i + 1,
                "Massa Sampel (g)": massa_sampel,
                "Massa Endapan (g)": massa_endapan,
                "Faktor Gravimetri": hasil["faktor_gravimetri"],
                "Massa Analit (g)": hasil["massa_analit"],
                "Kadar Analit (%)": hasil["kadar"]
            })

        df = pd.DataFrame(data_hasil)

        daftar_kadar = df[
            "Kadar Analit (%)"
        ].tolist()

        statistik = hitung_statistik(daftar_kadar)

        rata_rata = statistik["rata_rata"]
        sd = statistik["standar_deviasi"]

        error = hitung_error(
            rata_rata,
            kadar_teoritis
        )

        interpretasi = buat_interpretasi(
            data_analit["nama"],
            data_analit["endapan"],
            rata_rata,
            sd,
            kadar_teoritis,
            error
        )

        # =====================================
        # 6. HASIL PERHITUNGAN
        # =====================================

        st.divider()
        st.header("4. Hasil Analisis")

        st.subheader("Tabel Hasil Perhitungan")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        # =====================================
        # 7. RINGKASAN STATISTIK
        # =====================================

        st.subheader("Ringkasan Statistik")

        kolom1, kolom2, kolom3 = st.columns(3)

        kolom1.metric(
            "Rata-rata Kadar",
            f"{rata_rata:.4f}%"
        )

        kolom2.metric(
            "Standar Deviasi",
            f"{sd:.4f}%"
        )

        kolom3.metric(
            "Persen Error",
            f"{error:.4f}%"
        )

        # =====================================
        # 8. GRAFIK PERBANDINGAN
        # =====================================

        st.subheader(
            "Perbandingan Kadar Eksperimen dan Teoritis"
        )

        grafik = pd.DataFrame({
            "Jenis Kadar": [
                "Kadar Eksperimen",
                "Kadar Teoritis"
            ],
            "Kadar (%)": [
                rata_rata,
                kadar_teoritis
            ]
        })

        st.bar_chart(
            grafik,
            x="Jenis Kadar",
            y="Kadar (%)"
        )

        # =====================================
        # 9. INTERPRETASI OTOMATIS
        # =====================================

        st.subheader("Interpretasi Hasil")

        st.text(interpretasi)

        # =====================================
        # 10. DOWNLOAD DATA CSV
        # =====================================

        st.subheader("Unduh Data Hasil")

        df_csv = df.copy()

        df_csv["Rata-rata Kadar (%)"] = rata_rata
        df_csv["Standar Deviasi (%)"] = sd
        df_csv["Kadar Teoritis (%)"] = kadar_teoritis
        df_csv["Persen Error (%)"] = error

        file_csv = df_csv.to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            label="Download Hasil dalam CSV",
            data=file_csv,
            file_name="hasil_GraviCalc.csv",
            mime="text/csv"
        )

        st.success(
            "Perhitungan analisis gravimetri berhasil."
        )

    except ValueError as e:

        st.error(str(e))


# =====================================
# 11. CATATAN APLIKASI
# =====================================

st.divider()

st.caption(
    "GraviCalc merupakan alat bantu perhitungan "
    "analisis gravimetri. Pastikan endapan memiliki "
    "komposisi yang sesuai dan telah diproses "
    "sesuai prosedur analisis yang digunakan."
)
