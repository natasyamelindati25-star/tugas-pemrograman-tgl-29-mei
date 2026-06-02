def hitung_poin_belanja(total_transaksi, status_member):
    if status_member == False:
        return 0
    return total_transaksi // 20000

hasil = hitung_poin_belanja(100000, True)
print(hasil)