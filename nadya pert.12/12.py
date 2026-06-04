def fibonacci(n):
    if n < 1:
        return None
    if n < 3:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)


suku_fibon = int(input("Masukkan suku Fibonacci yang dicari: "))
print("Hasil Fibonacci suku ke-", suku_fibon, "adalah:", fibonacci(suku_fibon))