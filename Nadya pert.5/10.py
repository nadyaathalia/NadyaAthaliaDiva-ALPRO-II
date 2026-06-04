#nanad
pendapatan = float(input("Masukkan pendapatan bulanan Anda: "))
pajak = 0

#hitung pendapatan pertahunn
tahunan = pendapatan * 12

#Tarif pajal
if tahunan <= 60000000:
    pajak = tahunan * 0.05
elif tahunan <= 250000000:
    pajak = tahunan * 0.15
elif tahunan <= 500000000:
    pajak = tahunan * 0.25
else:
    pajak = tahunan * 0.30

print("Pajak penghasilan yang harus anda bayar adalah ", pajak, "rupiah")