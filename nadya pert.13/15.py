while True:
    try:
        bilangan = int(input("masukkan bilangan bulat: "))
        print("hasil pembagian 100 /", bilangan, "adalah", 100 / bilangan)
        break
    except ValueError:
        print("Peringatan: Kamu harus memasukkan angka bulat!")
    except ZeroDivisionError:
        print("Peringatan: Angka tidak boleh nol (tidak bisa dibagi nol)!")