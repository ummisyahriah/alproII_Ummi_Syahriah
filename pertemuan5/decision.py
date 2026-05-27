# soal no 1
print("output no 1: ")
print("-------------------------")
#comparison operator
X = 2
Y = 7
Z = 5

print(X==Y)
print(X==Z)
print(X!=Y)
print(X!=Z)
print(X<Y)
print(X<Z)
print(X>Y)
print(X>Z)
print(X<=Y)
print(X<=Z)
print(Y<=Z)
print(X>=Y)
print(X>=Z)
print(Y>=Z)

# soal no 2
print("output no 2: ")
print("-------------------------")
n = int(input("masukan nilai n: "))
if n<100:
    print("false")
else:
     print("true")


# soal no 3
print("output no 3: ")
print("-------------------------")
x = 11
if x < 100:
    print("x kurang dari 100")


# soal no 4
print("output no 4: ")
print("-------------------------")
x = 11
print("x: ", x)
if x > 10:
    print("x lebih dari 10")
if x < 100:
    print("x kurang dari 100")
if x == 11:
    print("x sama dengan 11")  


# soal no 5
print("output no 5: ")
print("-------------------------")
nilai=80
print("nilai: ", nilai)

if nilai > 90:
    print("nilainya A")
else:
    print("nilainya B") 


# soal no 6
print("output no 6: ")
print("-------------------------")
rating = float(input("rating: "))
if rating == 5:
    print("wajib dibeli")
elif rating >= 4.8:
    print("bagus banget, direkomendasikan untuk dibeli")
elif rating == 4.7:
    print("pikir-pikir lagi deh")
else:
    print("jangan dibeli")


# soal no 7
print("output no 7: ")
print("-------------------------")
angka1 = int(input("Masukkan angka pertama: "))
angka2 = int(input("Masukkan angka kedua: "))

if angka1 > angka2:
    angka_besar = angka1
else:
    angka_besar = angka2

    print("Angka yang lebih besar adalah:", angka_besar)

# soal no 8
print("output no 8: ")
print("-------------------------")
angka1 = int(input("Masukkan angka pertama: "))
angka2 = int(input("Masukkan angka kedua: "))
angka3 = int(input("Masukan angka ketiga: "))

if angka1 > angka2 and angka1 > angka3:
    print("angka  terbesar adalah ", angka1)
elif angka2 > angka1 and angka2 > angka3:
    print("angka  terbesar adalah ", angka2)
else:
    print("angka  terbesar adalah ", angka3)


# soal no 9 # fungsi max ()
print("output no 9: ")
print("-------------------------")
a = int(input("nilai a: "))
b = int(input("nilai b: "))
c = int(input("nilai c: "))

angka_terbesar = max(a, b, c)
print("angka terbesarnya adalah ", angka_terbesar)


# soal no 10
print("output no 10: ")
print("-------------------------")
print("Pajak Penghasilan")

pendapatan = float(input("Pendapatan per tahun: "))

if pendapatan > 500000000:
    pajak = 30/100
elif pendapatan > 250000000:
    pajak = 25/100
elif pendapatan > 60000000:
    pajak = 15/100
else:
    pajak = 5/100

print("Tarif pajak:", pajak * 100, "%")
print("pajak penghasilan yang harus anda bayar adalah:", pendapatan * pajak)


# soal no 11
print("output no 11: ")
print("-------------------------")



# soal no 12
print("output no 12: ")
print("-------------------------")



# soal no 13
print("output no 13: ")
print("-------------------------")



# soal no 14
print("output no 14: ")
print("-------------------------")


# soal no 15
print("output no 15: ")
print("-------------------------")


