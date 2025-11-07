angka = int(input("masukkan angka faktorial : "))
hasil = 1
for i in range (1, angka+1):
    hasil = hasil*i
print("hasil faktorial angka {} adalah {}".format (angka, hasil))
    