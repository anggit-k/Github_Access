nama_mahasiswa = str(input("Masukkan nama mahasiswa : "))
banyak_matkul = int(input("Masukkkan jumlah mata kuliah : "))

ip_matkul = 0

for i in range(banyak_matkul):
    print(f"MK ke {i+1}")
    nama_matkul = str(input("Nama Mata Kuliah : "))
    nilai_matkul = int(input("Nilai Mata Kuliah(0-100) : "))
    
    ip_matkul += nilai_matkul
    ipk = ip_matkul / banyak_matkul
    
    if ipk < 60:
        kelulusan = "tidak lulus"
    else:
        kelulusan = "lulus"
print("Nama mahasiswa : {}".format(nama_mahasiswa))
print("Kelulusan : {}".format(kelulusan))