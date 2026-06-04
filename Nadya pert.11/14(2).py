def tahun_kabisat(tahun):
    if (tahun % 400 == 0) or (tahun % 4 == 0 and tahun % 100 != 0):
        return True
    else:
        return False

def hari_didalam_bulan(tahun, bulan):
    # Validasi bulan
    if bulan < 1 or bulan > 12:
        return None
    hari_dalam_bulan = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if bulan == 2 and tahun_kabisat(tahun):
        return 29
    return hari_dalam_bulan[bulan]

def hari_pada_tahun(tahun, bulan, hari):
    # Cek apakah tanggalnya masuk akal
    batas_hari = hari_didalam_bulan(tahun, bulan)
    if batas_hari is None or hari < 1 or hari > batas_hari:
        return None

    total_hari = 0
    # Tambahkan hari dari bulan-bulan sebelumnya
    for b in range(1, bulan):
        total_hari += hari_didalam_bulan(tahun, b)

    # Tambahkan sisa harinya
    total_hari += hari
    return total_hari

print(hari_pada_tahun(2000, 12, 31))