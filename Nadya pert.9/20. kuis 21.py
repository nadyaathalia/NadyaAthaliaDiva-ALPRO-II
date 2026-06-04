tebakan = [3, 7, 11, 42, 34, 49]
undian = [5, 9, 11, 42, 3, 49]
benar = 0

for angka in tebakan:
    if angka in undian:
        benar += 1
print("Berapa kali anda menebak dengan benar?")
print(benar)

