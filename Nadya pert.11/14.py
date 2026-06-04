def Liter100km_ke_mpg(liter):
    galon = liter / 3.785411784
    mil = 100000 / 1609.344
    return mil / galon
#return nya angka 235.214583
def mpg_ke_Liter100km(mpg):
    liter = 3.785411784
    km100 = (mpg * 1609.344) / 100000
    return liter / km100
#return nya angka 235.214583
print(Liter100km_ke_mpg(3.9))
print(Liter100km_ke_mpg(7.5))
print(Liter100km_ke_mpg(10.))
print(mpg_ke_Liter100km(60.3))
print(mpg_ke_Liter100km(31.4))
print(mpg_ke_Liter100km(23.5))

