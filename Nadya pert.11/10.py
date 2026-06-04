def tahun_kabisat(tahun):
    if (tahun % 400 == 0) or (tahun % 4 == 0 and tahun % 100 != 0):
        return True
    else:
        return False

def hari_didalam_bulan(tahun, bulan):
    hari_dalam_bulan = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    
    if bulan == 2 and tahun_kabisat(tahun):
        return 29
    
    return hari_dalam_bulan[bulan]

data_uji = [1900, 2000, 2016, 1987]
data_bulan = [2, 2, 1, 11]
data_hasil = [28, 29, 31, 30]

for i in range(len(data_uji)):
    thn = data_uji[i]
    bln = data_bulan[i]
    print(thn, bln, "-> ", end="")
    hasil = hari_didalam_bulan(thn, bln)
    if hasil == data_hasil[i]:
        print("Ok")
    else:
        print("Gagal")
