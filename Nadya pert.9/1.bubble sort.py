my_list = [8, 10, 6, 2, 4]
swapped = True #inisiasi awal untuk memasuki loop

while swapped:
    swapped = False #untuk mengindikasi bahwa tidak ada proses penukaran elemen
    for i in range(len(my_list) - 1): #melakukan perulanga sepanjang banyaknya elemen dikurang 1
        if my_list[i] > my_list[i + 1]: #membandingka elemen saat ini dgn elemen di depannya
           swapped = True
           my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i] #proses pertukaran

        print(my_list) #cetak isi list
