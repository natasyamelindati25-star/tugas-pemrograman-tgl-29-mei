def buat_username(nama_lengkap, tahun_lahir):
    nama_depan = nama_lengkap.split()[0].lower()
    dua_angka = str(tahun_lahir)[-2:]
    return nama_depan + dua_angka

# Contoh penggunaan
hasil = buat_username("natasya melinda", 2007)
print(hasil)