list_asli = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]
wadah_baru = [] # Ini temporary work area-nya

for angka in list_asli:
    if angka not in wadah_baru:
        wadah_baru.append(angka)

print("List unik:", wadah_baru)