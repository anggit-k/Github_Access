umur_tiap_anggota = int(input("masukkan umur setiap anggota:"))
umur_anggota = int(input("masukkan jumlah anggota:"))
total_umur = umur_tiap_anggota * umur_anggota

if total_umur <=95:
    print("Maka boleh mengikuti pertadingan")
else:
    print("Maka tidak boleh mengikuti pertadingan")
