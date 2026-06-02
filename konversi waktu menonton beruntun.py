def konversi_menit(jumlah_episode, durasi_per_episode):
    total_menit = jumlah_episode * durasi_per_episode

    jam = total_menit // 60
    menit_sisa = total_menit % 60

    return jam, menit_sisa


# Contoh penggunaan
jam, menit = konversi_menit(5, 45)

print("Jam:", jam)
print("Menit:", menit)