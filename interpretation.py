def buat_interpretasi(
    nama_analit,
    endapan,
    rata_rata,
    sd,
    kadar_teoritis,
    error
):

    selisih = rata_rata - kadar_teoritis

    if selisih > 0:
        kondisi = "lebih tinggi"
    elif selisih < 0:
        kondisi = "lebih rendah"
    else:
        kondisi = "sama dengan"

    interpretasi = f"""
HASIL ANALISIS GRAVIMETRI

Analit yang dianalisis adalah {nama_analit}
dengan bentuk endapan {endapan}.

Rata-rata kadar analit sebesar
{rata_rata:.4f}% dengan standar deviasi
{sd:.4f}%.

Hasil eksperimen {kondisi} daripada
kadar teoritis sebesar
{kadar_teoritis:.4f}%.

Persen error yang diperoleh adalah
{error:.4f}%.

Standar deviasi menunjukkan variasi
antarulangan, sedangkan persen error
menunjukkan perbedaan hasil eksperimen
terhadap nilai teoritis.

Evaluasi penerimaan hasil perlu
disesuaikan dengan standar metode
analisis yang digunakan.
"""

    return interpretasi
