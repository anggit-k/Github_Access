barang_dibeli = int(input("masukkan jumlah barang yang ingin dibeli :"))
total_bayar = 0
total_harga = 0

for i in range(barang_dibeli):
    print(f"Barang ke {i+1}")
    nama = str(input("Masukkan nama barang :"))
    harga = int(input("Masukkan harga barang :"))
    jumlah = int(input("Masukkan jumlah barang :"))
    
    subtotal = total_bayar + (harga * jumlah)
    total_harga += subtotal
    if total_harga > 50000:
        diskon = total_harga - (10/100 * total_harga)
        bayar = diskon
    else:
        diskon = total_harga
        bayar = total_harga

print("===== Struk Pembayaran =====")
print("Harga yang harus dibayar adalah : Rp. {}".format(bayar))
print("===== Terimakasih Telah Berbelanja =====")