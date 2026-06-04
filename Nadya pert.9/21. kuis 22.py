my_list = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]
tempo_list = []

for angka in my_list:
    if angka not in tempo_list:
        tempo_list.append(angka)

print("List angka unik:" , tempo_list)


