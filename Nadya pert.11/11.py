def tahun_kabisat(tahun):
    return (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0)

def hari_didalam_bulan(tahun, bulan):
    # gt deh
    if bulan in [4, 6, 9, 11]:
        return 30
    elif bulan == 2:
        return 29 if tahun_kabisat(tahun) else 28
    else:
        return 31 # Selain itu pasti 31 (kecuali inputnya ngawur)

def hari_pada_tahun(tahun, bulan, hari):
    total = 0
    # Looping buat nambahin hari bulan-bulan sebelumnya
    for m in range(1, bulan):
        total += hari_didalam_bulan(tahun, m)
    return total + hari

print(hari_pada_tahun(2000, 12, 31))

