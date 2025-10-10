#nilai = 80

#if nilai >80:
    #print("Nilai A")
#elif nilai >=65:
    #print("Nilai B")
#elif nilai >=51:
    #print("Nilai C")
#else:
    #print("Nilai D")
    
nilai_MK_PD = "A"
kehadiran = 80

#operator and
if nilai_MK_PD == "A" and kehadiran==100: #kedua kondisi harus sesuai agar true
    print("Dapat mengambil matkul basis data")
else:
    print("Tidak dapat mengambil matkul basis data")

#operator or
if nilai_MK_PD == "A" or kehadiran==80: #cukup salah satu kondisi harus sesuai agar true
    print("Dapat mengambil matkul basis data")
else:
    print("Tidak dapat mengambil matkul basis data")
    