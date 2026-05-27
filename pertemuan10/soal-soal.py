#soal no 1
#list comprehensions
print("output no 1: ")
print("-------------------------")
pangkat = [x ** 2 for x in range(10)]
print("hasilnya adalah ", pangkat)
dua_pangkat = [2 ** i for i in range(8)]
print("hasilnya adalah ", dua_pangkat)
ganjil = [x for x in pangkat if x % 2 != 0]
print("angka ganjil: ", ganjil)  
genap = [ x for x in dua_pangkat if x % 2 == 0]
print("angka genap: ", genap)

#soal 2
#array 2 dimensi-1
KOSONG = "."
papan_catur = []
for i in range(8):
    baris = [ KOSONG for _ in range(8)]
    papan_catur.append(baris)

print(papan_catur)

#array 2 dimensi-2
papan_catur = [[KOSONG for i in range(8)] for j in range(8)]

papan_catur[0][0] = "Benteng"
papan_catur[0][7] = "Benteng"
papan_catur[7][0] = "Benteng"
papan_catur[7][7] = "Benteng"
papan_catur[4][2] = "Kuda"
print("\noutput no 2: ")
print("-------------------------")
print("Isi kotak [4][2]:", papan_catur[4][2])
print("Isi kotak [0][0]:", papan_catur[0][0])

#soal 3 
#list_multidimensi 
print("\noutput no 3: ")
print("-------------------------")
# Membuat list multidimensi (2 baris x 3 kolom)
menu = [
    ["Kopi", "Teh", "Susu"],  # Baris 0
    ["Roti", "Donat", "Kue"]   # Baris 1
]
# Mau ambil "Donat"? 
# Ada di Baris 1, Kolom 1
print(menu[1][1]) 

# Mau ambil "Teh"?
# Ada di Baris 0, Kolom 1
print(menu[0][1])


#soal 4
#fungsi berparameter

print("\noutput no 4:")
print("-------------------------")
def pesan(angka):
    print("Masukan sebuah angka: ", angka)
pesan(3)

# positional argumen passing
def perkenalan(nama_depan, nama_belakang):
    print("Halo perkenenalkan nama saya: ", nama_depan, nama_belakang)

perkenalan("miu", "yeyey")
perkenalan("init", "iyup")

#keyword argumen passing
def perkenalan(nama_depan, nama_belakang):
    print("Halo perkenenalkan nama saya: ", nama_depan, nama_belakang)
    
perkenalan(nama_depan="mium", nama_belakang="immu")
perkenalan(nama_depan="init", nama_belakang="iyup")

# mixing passing
def penjumlahan(a,b,c):
    print(a, "+", b, "+", c, "=", a+b+c)

penjumlahan(1,2,3)
penjumlahan(c=1, a=2, b=3)
penjumlahan(a=3, c=1, b=2)
penjumlahan(c=3, a=1, b=2)

# Fungsi 3 parameter
def alamat(jalan, kota, kodepos):
    print("Alamat anda di ", "Jl. ", jalan, "Kota/Kab.", kota, "Kodepos: ", kodepos)
jln = input("Masukan nama jalan: ")
kt = input("Masukan nama Kab/Kota: ")
kp = input("Masukan nama Kodepos: ")
alamat(jln, kt, kp)

# pre define
def nama(nama_depan, nama_belakang="INIT"):
    print(nama_depan, nama_belakang)

nama("kekey")
print("init", "iyup")

#soal5_kuis1 
print("\noutput no 5: ")
print("-------------------------")
angka = list(range(1, 11))
print("list: ", angka)
angka = [n * 3 for n in range(1, 11) if n % 2 == 0]
print("list terbaru: ", angka)

#soal6_kuis 2
print("\noutput no 6: ")
print("-------------------------")
matriks= [[(i * 3 + j + 1) for j in range(3)] for i in range(3)]

for baris in matriks:
    print(baris)

#soal7_kuis 3 
print("\noutput no7: ")
print("-------------------------")
data = [[2, 4], [6, 8], [10, 12]]
allData = []

for angka in data:
    for semua_list in angka:
        allData.append(semua_list)
print("list awal: ", data)
print("menampilkan semua elemen: ", allData)

#soal8_kuis 4
print("\noutput soal no 8: ")
print("-------------------------")
print("menghitung luas persegi panjang")
# p dan l di sini adalah PARAMETER
def cetak_luas(p, l):
    print(f"Luas dengan panjang {p} dan lebar {l} adalah: {p * l}")

cetak_luas(8, 5)
cetak_luas(10, 2) 