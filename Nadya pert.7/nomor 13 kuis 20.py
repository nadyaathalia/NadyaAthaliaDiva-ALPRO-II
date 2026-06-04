# list kosong exo
exo = []

#2. masukkan anggota dgn append
exo.append("Suho")
exo.append("Kai")
exo.append("Chanyeol")
exo.append("Sehun")

#3. for untuk anggota tambahan
anggota = ["DO", "Baekhyun", "Kris", "Lay", "Luhan", "Tao", "Chen"]
for member in anggota:
    exo.append(member)

#4. hapus anggota 
del exo[9] #hapus tao
del exo[8] #hapus luhan
del exo[6] #hapus kris

#5. insert xiumin
# list setalah 3 keluar ['Suho', 'Kai', 'Chanyeol', 'Sehun', 'DO', 'Baekhyun', 'Lay', 'Chen']
exo.insert(-3, "Xiumin")

print("Anggota EXO tersisa:", exo)

print("Jumlah Anggota EXO:", len(exo))


