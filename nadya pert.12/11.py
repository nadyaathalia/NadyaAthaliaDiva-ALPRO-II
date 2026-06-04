def faktorial(n):
    if n < 0:
        return None
    if n < 2:
        return 1
    return n * faktorial(n-1)

angka_faktorial = int(input("Masukkan angka faktorial: "))
print("Hasil", angka_faktorial, "! adalah:", faktorial(angka_faktorial))
