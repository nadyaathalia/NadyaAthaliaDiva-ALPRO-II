def hitung_imt(berat, tinggi):
    imt = berat / (tinggi ** 2) #hitung nilai imt
    return imt

berat = float(input("Masukkan berat badan anda (kg): "))
tinggi = float(input("Masukkan tinggi badan anda (m): "))

index_massa_tubuh = hitung_imt(berat, tinggi)
kategori = ["Normal", "Gemuk", "Obesitas"]
#ketegorikan nilai imt yg sudah di dapat
if 18.5 <= index_massa_tubuh <= 25.0:
    print("Index massa tubuh anda adalah ", index_massa_tubuh, "termasuk kategori ", kategori[0])
elif 25.0 < index_massa_tubuh <= 27.0:
    print("Index massa tubuh anda adalah ", index_massa_tubuh, "termasuk kategori ", kategori[1])
else: print("Index massa tubuh anda adalah ", index_massa_tubuh, "termasuk kategori ", kategori[2], ". Anda harus diet!")