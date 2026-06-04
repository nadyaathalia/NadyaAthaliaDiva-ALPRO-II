KOSONG = "."
Benteng = "B"
Kuda = "K" 
#list comperehensionnya
papan_catur = [[KOSONG for i in range(8)] for j in range(8)]

#benteng benteng
papan_catur[0][0] = Benteng
papan_catur[0][7] = Benteng
papan_catur[7][0] = Benteng
papan_catur[7][7] = Benteng

#KUDA KUDA
papan_catur[2][4] = Kuda
#Menampilkan papan catur
for baris in papan_catur:
    print(baris)
