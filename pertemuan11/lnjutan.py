#soal no 8:
print("output no 8: ")
print("-------------------------")
def fungsi_list_aneh(n):
    list_aneh = []

    for i in range(0, n):
        list_aneh.insert(0,i)

    return list_aneh

print(fungsi_list_aneh(5))

#soal no 9:
print("\noutput no 9: ")
print("-------------------------")
def tahun_kabisat(tahun):
    # kabisat
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        return True
    
    return False

data_uji = [1900, 2000, 2016, 1987]
data_hasil = [False, True, True, False]

for i in range(len(data_uji)):
    th = data_uji[i]
    print("tahun", th, "->", end="")
    hasil = tahun_kabisat(th)
    if hasil == data_hasil[i]:
        print("Ok")
    else:
        print("Gagal")

# soal no 10:
print("\noutput no 10: ")
print("-------------------------")
def tahun_kabisat(tahun):
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        return True
    return False

def hari_didalam_bulan(tahun, bulan):
    # bulan dengan 31 hari
    if bulan in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    # bulan dengan 30 hari
    elif bulan in [4, 6, 9, 11]:
        return 30
    # khusus Februari
    elif bulan == 2:
        if tahun_kabisat(tahun):
            return 29
        else:
            return 28
    return None

# Data Uji
data_uji = [1900, 2000, 2016, 1987]
data_bulan = [2, 2, 1, 11]
data_hasil = [28, 29, 31, 30]

for i in range(len(data_uji)):
    thn = data_uji[i]
    bln = data_bulan[i]
    print(thn, bln, "->", end=" ")
    hasil = hari_didalam_bulan(thn, bln)
    if hasil == data_hasil[i]:
        print("Ok")
    else:
        print("Gagal")

#soal no 11:
print("\noutput no 11: ")
print("-------------------------")
def tahun_kabisat(tahun):
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        return True
    return False

def hari_didalam_bulan(tahun, bulan):
    if bulan in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif bulan in [4, 6, 9, 11]:
        return 30
    elif bulan == 2:
        if tahun_kabisat(tahun):
            return 29
        else:
            return 28
    return None

def hari_pada_tahun(tahun, bulan, hari):
    maks_hari = hari_didalam_bulan(tahun, bulan)
    if maks_hari is None or hari < 1 or hari > maks_hari:#Validasi dulu
        return None
    
   
    total_hari = 0
    for b in range(1, bulan):
        total_hari += hari_didalam_bulan(tahun, b) #Hitung total hari
    
    
    total_hari += hari #Tambahkan dengan tanggal hari ini
    return total_hari

print(hari_pada_tahun(2000, 12, 31))

#soal no 12:
print("\noutput no 12: ")
print("-------------------------")
def cek_prima(bilangan):
    if bilangan <= 1:
        return False
    for i in range(2, bilangan):
        if bilangan % i == 0:
            return False
    return True

for i in range(1, 20):
    if cek_prima(i + 1):
        print(i + 1, end=" ")
print()

#soal no 13:
print("\noutput no 13: ")
print("-------------------------")
def cek_prima(bilangan):
    if bilangan <= 1:
        return False
    for i in range(2, bilangan):
        if bilangan % i == 0:
            return False
    return True

for i in range(1, 20):
    if cek_prima(i + 1):
        print(i + 1, end=" ")
print()

# soal no 14:
print("\noutput no 14: ")
print("-------------------------")
def Liter100km_ke_mpg(liter):
    mil = 100000 / 1609.344
    galon = liter / 3.785411784  # liter ke galon
    return mil / galon

def mpg_ke_Liter100km(mil):
    km100 = (mil * 1.609344) / 100
    liter = 3.785411784 # 1 galon ke liter
    return liter / km100

print(Liter100km_ke_mpg(3.9))
print(Liter100km_ke_mpg(7.5))
print(Liter100km_ke_mpg(10.))
print(mpg_ke_Liter100km(60.3))
print(mpg_ke_Liter100km(31.4))
print(mpg_ke_Liter100km(23.5))