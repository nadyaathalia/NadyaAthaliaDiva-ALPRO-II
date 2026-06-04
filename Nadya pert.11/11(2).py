def tahun_kabisat(tahun):
    # Logika dasar tahun kabisat
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        return True
    else:
        return False

def hari_didalam_bulan(tahun, bulan):
    # Cek satu-satu kelompok bulan menggunakan operator 'in'
    if bulan in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif bulan in [4, 6, 9, 11]:
        return 30
    elif bulan == 2:
        # Cek kondisi khusus Februari
        if tahun_kabisat(tahun):
            return 29
        else:
            return 28
    return None

def hari_pada_tahun(tahun, bulan, hari):
    jumlah_hari = 0
    # Menggunakan perulangan untuk menjumlahkan hari per bulan
    for b in range(1, bulan):
        jumlah_hari += hari_didalam_bulan(tahun, b)
    
    # Menambahkan sisa hari dari parameter terakhir
    jumlah_hari += hari
    return jumlah_hari

# Menampilkan hasil untuk 31 Desember 2000
print(hari_pada_tahun(2000, 12, 31))