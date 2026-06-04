print("~~Ensiti Ilichil~~")
bilangan = 1
print(bilangan)

def return_bilangan():
    global bilangan
    bilangan = 27
    return bilangan

print(return_bilangan())
print(bilangan)

