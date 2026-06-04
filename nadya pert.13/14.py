while True:
    try:
        bilangan = int(input("masukkan bilangan natural: "))
        print("kebalikan dari ", bilangan, "adalah ", 1/bilangan)
        break
    except:
        print("Peringatan: bilangan yang dimasukkan bukan bilangan bulat!")