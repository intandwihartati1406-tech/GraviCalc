def hitung_faktor_gravimetri(data):

    fg = (
        data["koef_analit"]
        * data["massa_molar_analit"]
    ) / (
        data["koef_endapan"]
        * data["massa_molar_endapan"]
    )

    return fg


def hitung_gravimetri(
    massa_sampel,
    massa_endapan,
    data
):

    if massa_sampel <= 0:
        raise ValueError(
            "Massa sampel harus lebih dari nol."
        )

    if massa_endapan < 0:
        raise ValueError(
            "Massa endapan tidak boleh negatif."
        )

    fg = hitung_faktor_gravimetri(data)

    massa_analit = massa_endapan * fg

    kadar = (
        massa_analit / massa_sampel
    ) * 100

    return {
        "faktor_gravimetri": fg,
        "massa_analit": massa_analit,
        "kadar": kadar
    }
