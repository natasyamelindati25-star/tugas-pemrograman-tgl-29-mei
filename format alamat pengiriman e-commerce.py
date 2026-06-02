def format_alamat(jalan, kota, provinsi, kode_pos):
    alamat = "Jalan: " + jalan + ", Kota: " + kota + ", " + provinsi + " (" + str(kode_pos) + ")"
    return alamat

# Contoh penggunaan
hasil = format_alamat(
    "Jl. Merdeka No. 10",
    "Bandung",
    "Jawa Barat",
    40111
)

print(hasil)