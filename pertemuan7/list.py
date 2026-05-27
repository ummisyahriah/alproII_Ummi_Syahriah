# soal no 1
print("\noutput no 1: ")
print("-------------------------")
angka= [11, 9, 7, 18, 6]
print("isi dari list awal: ", angka)

angka[0]= 111
print("\nisi list sebelumnya: ", angka)
angka[1]= angka[4]
print("isi dari list terbaru: ", angka)

# soal no 2
print("\noutput no 2: ")
print("-------------------------")
angka= [11, 9, 7, 18, 6]
print(angka[0])
print(angka[1])
print(angka)


# soal no 3
print("\noutput no 3: ")
print("-------------------------")
angka= [11, 9, 7, 18, 6]
print("isi dari list awal: ", angka)

angka[0]= 111
print("\nisi list sebelumnya: ", angka)

angka[1]= angka[4]
print("isi dari list terbaru: ", angka)

print("\nPanjang List: ", len(angka))



# soal no 5
print("\noutput no 5: ")
print("-------------------------")
angka= [11, 9, 7, 18]
print(angka[-1])
print(angka[-4])

# soal no 6
print("\noutput no 6: ")
print("-------------------------")
topi_list = [3, 5, 7, 9, 11]
topi_list[2]= int(input("Masukan Angka: "))
del topi_list[-5]
print("\npanjang list sekarang hanya ada ", len(topi_list))
print("\nyaitu: ", topi_list)


# soal no 7
print("\noutput no 7: ")
print("-------------------------")
angka= [11, 9, 7, 18, 6]
print(len(angka))
print(angka)

angka.append(4)
print(len(angka))
print(angka)

angka.insert(3, 5)
print(len(angka))
print(angka)

# soal no 8
print("\noutput no 8: ")
print("-------------------------")
my_list =[] #list kosong

# Mengisi list dengan append yang berulang 
for i in range(5):
    my_list.append(i + 1)

print(my_list)


# soal no 9
print("\noutput no 9: ")
print("-------------------------")
ur_list = []

for i in range(5):
    ur_list.insert(0, i + 1)

print(ur_list)


# soal no 10
print("\noutput no 10: ")
print("-------------------------")
my_list = [11, 9, 7, 18, 6]
total = 0

for i in range(len(my_list)):
    total += my_list[i]

print("jadi jumlahnya dalah", total)


# soal no 11
print("\noutput no 11: ")
print("-------------------------")
my_list = [11, 9, 7, 18, 6]
total = 0

for i in my_list:
    total += i

print("jadi jumlah indeksnya adalah", total)


# soal no 12
print("\noutput no 12: ")
print("-------------------------")
#cara manual 
my_list = [11, 9, 7, 18, 6]

my_list[0], my_list[4] = my_list[4], my_list[0]
my_list[1], my_list[3] = my_list[3], my_list[1]

print("hasil list dg cara manual: ", my_list)

#menggunakan for
my_list = [11, 9, 7, 18, 6]
length = len(my_list) 

for i in range(length // 2):
    my_list[i], my_list[length - i - 1] = my_list[length - i - 1], my_list[i]

print("Hasil list dg for:", my_list)


# soal no 13
print("\noutput no 13: ")
print("-------------------------")
#Langkah 1
exo = []
#langkah 2
#menambahkan anggota menggunakan.append()
exo.append("Suho")
exo.append("Kai")
exo.append("Chanyeol")
exo.append("Sehun")
print("anggota awal exo: ", exo)

exo_baru = ["DO", "Baekhyun", "Kris", "Lay", "Luhan", "Tao", "Chen"]
# Langkah 3
#menambahkan anggota exo dengan exo_baru
for i in exo_baru:
    exo.append(i)

print("anggota tambahan exo: ", exo_baru)
print("anggota sementara exo: ", exo)
#Langkah 4
#menghapus anggota 
del exo[8:10] # Menghapus Tao dan Luhan 
del exo[6] # Menghapus Kris
print("anggota exo yang tersisa: ", exo)
#Langkah 5
# menambahkan Xiumin
exo.insert(6, "Xiumin")
print("anggota exo terbaru : ", exo)
print("jumlah anggota: ", len(exo))

# soal no 4
print("\noutput no 4: ")
print("-------------------------")
angka= [11, 9, 7, 18, 6]
del angka[3]
print(len(angka))
print(angka)
print(angka[4])
angka[4]=6

