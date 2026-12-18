import statistics


def hitung_statistik(daftar_kadar):

    if len(daftar_kadar) < 2:
        raise ValueError(
            "Minimal diperlukan dua ulangan."
        )

    rata_rata = statistics.mean(daftar_kadar)

    sd = statistics.stdev(daftar_kadar)

    return {
        "rata_rata": rata_rata,
        "standar_deviasi": sd
    }


def hitung_error(rata_rata, kadar_teoritis):

    if kadar_teoritis <= 0:
        raise ValueError(
            "Kadar teoritis harus lebih dari nol."
        )

    error = (
        abs(rata_rata - kadar_teoritis)
        / kadar_teoritis
    ) * 100

    return error
