
# soal no 2
print("output no 2: ")
print("-------------------------")
counter = 15
while counter > 10:
    print(counter)
    counter -= 2


# soal no 3
print("\noutput no 3: ")
print("-------------------------")
# membuat variabel angka ganjil dan angka genap
angka_genap = 0
angka_ganjil = 0
# membaca angka pertama
angka = int(input("Masukkan suatu angka atau ketik angka 0 untuk berhenti: "))


while angka != 0: # cek apakah angka tidak sama dengan 0
    if angka % 2 == 1: # mengecek apakah sisa bagi angka dengan 2 adalah 1
        angka_ganjil += 1
    else:
        angka_genap += 1
    
    # membaca angka selanjutnya
    angka = int(input("Masukkan suatu angka atau ketik angka 0 untuk berhenti: "))


# menampilkan total angka ganjil dan angka genap
print("Jumlah Angka Ganjil: ", angka_ganjil)
print("Jumlah Angka Genap: ", angka_genap)


# soal no 4
print("\noutput no 4: ")
print("-------------------------")
secret_number = 11
print(
"""
+=======================================+
| Selamat datang di game saya, muggle!  |
| masukkan suatu angka dan tebak        |
| angka berapa yang saya pilih          |
| untuk kamu.                           |
| Jadi, berapa angka rahasianya?        |
+=======================================+
"""
)
tebakan = int(input("Masukkan angka: "))
while tebakan != secret_number:
    print("hahaha ! kamu nyangkut deh di Loop saya")
    tebakan = int(input("Masukkan angka lagi: "))

print("Selamat, Muggle! kamu bebas sekarang!")

# soal no 5
print("\noutput no 5: ")
print("-------------------------")
for a in range(10):
    print("nilai a saat ini adalah", a)

for b in range(2, 8):
    print("nilai b saat ini adalah", b)

for c in range(2, 8, 3):
    print("nilai c saat ini adalah", c)

for d in range(1, 1):
    print("nilai d saat ini adalah", d)

for e in range(2,1):
    print("nilai e saat ini adalah", e)

# soal no 6
print("\noutput no 6: ")
print("-------------------------")
power = 1
for expo in range(11):
    print("2 pangkat", expo, "adalah", power)
    power *= 2


# soal no 7
print("\noutput no 7: ")
print("-------------------------")
# Contoh break
print("Instruksi break:")
for i in range(1,6):
    if i == 3:
        break
    print("Bagian ini ada di dalam loop.", i)
print("Bagian ini ada di luar loop.")

# Contoh continue
print("\nInstruksi continue:")
for i in range(1,6):
    if i == 3:
        continue
    print("Bagian ini ada di dalam loop.", i)
print("Bagian ini ada di luar loop.")


# soal no 8
print("\noutput no 8: ")
print("-------------------------")
secret_number = 11
print("=== Game Tebak Angka Rahasia Pesulap ===")
print("Tebak angka rahasia yang dipilih pesulap!")

while True:
    tebakan = int(input("Masukkan angka tebakanmu: "))
    if tebakan == secret_number:
        print("Selamat, Muggle! kamu bebas sekarang!")
        break
    else:
        print("hahaha ! kamu nyangkut deh di Loop saya")

# soal no 9
print("\noutput no 9: ")
print("-------------------------")
kata = input("Masukkan sebuah kata: ")
kata = kata.upper()
for huruf in kata:
    if huruf == "A" or huruf == "I" or huruf == "U" or huruf == "E" or huruf == "O":
        continue
    else:
        print(huruf)

# soal no 10
print("\noutput no 10: ")
print("-------------------------")
u = 9
while u > 4 :
    print(u)
    u -= 3
else:
    print("else: ", u)

# soal no 11
print("\noutput no 11: ")
print("-------------------------")
for u in range (9):
    print(u)
else:
    print("else: ", u)

# soal no 1
print("output no 1: ")
print("-------------------------")
while True:
    print("silhkan masuk jika anda manusia")


