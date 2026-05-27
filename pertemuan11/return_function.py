# soal no 1
print("output no 1: ")
print("-------------------------")
def selamat_ulang_tahun(harapan=True):
    print("tiga...")
    print("dua...")
    print("satu...")
    if not harapan:
        return
    
    print("selamat ulang tahun")
selamat_ulang_tahun() #pemnggilan tanpa argumen

#soal no 2
print("\noutput no 2: ")
print("-------------------------")
def selamat_ulang_tahun(harapan=True):
    print("tiga...")
    print("dua...")
    print("satu...")
    if not harapan:
        return
    
    print("selamat ulang tahun")
selamat_ulang_tahun(False) #pemanggilan dengan argumen False 

#soal no 3
print("\noutput no 3: ")
print("-------------------------")

def fungsi_baik():
    return "rajin"

x = fungsi_baik()
print("hasil dari fungsi baik adalah ", x)

#soal n0 4:
print("\noutput no 4: ")
print("-------------------------")
def fungsi_happy():
    print("hi, iam so happy")
    return 123

print("coklat ini sangat enak!")
fungsi_happy()
print("matcha ini tidak kalah enak")

#soal no 5:
print("\noutput no 5: ")
print("-------------------------")
def fungsi_aneh(n):
    if(n % 2 == 0):
        return True

print(fungsi_aneh(11))
print(fungsi_aneh(12))

#soal no 6:
print("\noutput no 6: ")
print("-------------------------")
def penjumlahan_list(lst):
    s = 0

    for elemen in lst:
        s += elemen 
    
    return s
print("jumlah nilai pada elemen:", penjumlahan_list([10, 13, 15]))

#soal no 7:
print("\noutput no 7: ")
print("-------------------------")
def penjumlahan_list(lst):
    s = 0

    for elemen in lst:
        s += elemen 
    
    return s
print("jumlah nilai pada elemen: ", penjumlahan_list(7))


#soal no 8:
print("output no 8: ")
print("-------------------------")
def fungsi_list_aneh(n):
    list_aneh = []

    for i in range(0, n):
        list_aneh.onsert(0,i)

    return list_aneh

print(fungsi_list_aneh(5))

# soal no 9:
print("\noutput no 9: ")
print("-------------------------")

#soal no 10:
print("output no 2: ")
print("-------------------------")

#soal no 11:
print("output no 2: ")
print("-------------------------")

#soal no 12:
print("output no 2: ")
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
print("output no 2: ")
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
