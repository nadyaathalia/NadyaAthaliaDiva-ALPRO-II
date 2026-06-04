#nanad
#membaca 3 angka
angka1 = int(input("Masukkan angka pertama: "))
angka2 = int(input("Masukkan angka ke dua: "))
angka3 = int(input("Masukkan angka ke tiga: "))

if angka1 > angka2 and angka1 > angka3:
    angka_besar = angka1
elif angka2 > angka1 and angka2 > angka3:
    angka_besar = angka2
else:
    angka_besar = angka3

print("Angka paling besar adalah", angka_besar)