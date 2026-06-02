def estimasi_tiba(jarak_km, kondisi_cuaca):
    if kondisi_cuaca == "hujan":
        return (jarak_km * 3) + 10
    else:
        return jarak_km * 3

hasil = estimasi_tiba(5, "hujan")
print(hasil)