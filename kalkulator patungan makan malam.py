def hitung_patungan(total_nota, jumlah_orang, persen_tips):
    # Menghitung nominal tips
    tips = total_nota * persen_tips / 100

    # Menghitung total setelah ditambah tips
    total_setelah_tips = total_nota + tips

    # Menghitung biaya per orang
    bayar_per_orang = total_setelah_tips / jumlah_orang

    return bayar_per_orang


# Input contoh
total_nota = 300000
jumlah_orang = 4
persen_tips = 10

# Memanggil fungsi
hasil = hitung_patungan(total_nota, jumlah_orang, persen_tips)

# Menampilkan hasil
print("Total nota:", total_nota)
print("Jumlah orang:", jumlah_orang)
print("Tips:", persen_tips, "%")
print("Bayar per orang: Rp", hasil)