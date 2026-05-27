# soal no 2
print("output no 2: ")
print("-------------------------")
bilangan = 11
def perkalian_bilangan(x):
    return x*bilangan 

print(perkalian_bilangan(9))

# soal no 3
print("\noutput no 3: ")
print("-------------------------")
def perkalian_bilangan(x):
    bilangan = 5
    return x*bilangan
print(perkalian_bilangan(7))

def perkalian_bilangan(x):
    bilangan = 8
    return x*bilangan
bilangan = 3
print(perkalian_bilangan(8))

# soal no 4
print("\noutput no 4: ")
print("-------------------------")
bilangan = 9
print(bilangan)

def return_bilangan():
    global bilangan 
    bilangan = 11
    return bilangan

print(return_bilangan())
print(bilangan)

# soal no 5
print("\noutput no 5: ")
print("-------------------------")
def hitung_imt():
    print("=== Program Hitung Indeks Massa Tubuh (IMT) ===")
    
    try:
        # User memasukkan berat (kg) dan tinggi (m)
        berat = float(input("Masukkan berat badan Anda (kg): "))
        tinggi = float(input("Masukkan tinggi badan Anda (m): "))

        # Rumus perhitungan IMT
        imt = berat / (tinggi * tinggi)

        print(f"\nSkor IMT Anda: {imt:.1f}")

        # Menentukan kategori berdasarkan hasil perhitungan
        if imt < 18.5:
            kategori = "Kurus (Kekurangan berat badan)"
        elif 18.5 <= imt <= 25.0:
            kategori = "Normal"
        elif 25.0 < imt <= 27.0:
            kategori = "Gemuk (Kelebihan berat badan)"
        else:
            kategori = "Obesitas"

        print(f"Hasil: {kategori}")
        
    except ValueError:
        print("Mohon masukkan angka yang valid untuk berat dan tinggi badan.")
    except ZeroDivisionError:
        print("Tinggi badan tidak boleh nol.")

# Menjalankan fungsi
hitung_imt()

# soal no 6
print("\noutput no 6: ")
print("-------------------------")
def cek_segitiga(a, b, c):
    if a + b <= c:
        return False
    if b + c <= a:
        return False
    if c + a <= b:
        return False
    return True
print(cek_segitiga(1, 1, 1))
print(cek_segitiga(1, 1, 3))

# soal no 7
print("\noutput no 7: ")
print("-------------------------")
# fungsi segitiga 2
def cek_segitiga(a, b, c):
    if a + b <= c or b + c <= a or c + a <= b:
        return False
    return True
print(cek_segitiga(1, 1, 1))
print(cek_segitiga(1, 1, 3))

# soal no 8
print("\noutput no 8: ")
print("-------------------------")
def cek_segitiga(a, b, c):
    return a + b > c and b + c > a and c + a > b
print(cek_segitiga(1, 1, 1))
print(cek_segitiga(1, 1, 3))

# soal no 9
print("\noutput no 9: ")
print("-------------------------")
def faktorial(n):
    # bilangan yang akan difaktorial harus lebih besar dari 0
    
    if n < 0:
        return None
    
    # 0! dan 1! nilainya sama (1)
    if n < 2:
        return 1
    
    hasil = 1
    # Kita mulai range dari 2 sampai n + 1 agar angka n ikut terhitung
    for i in range(2, n + 1):
        hasil = hasil * i
        
    return hasil

n = int(input("Masukkan nilai yang ingin di faktorial: "))
print(n, "! =", faktorial(n))

# soal no 10
print("\noutput no 10: ")
print("-------------------------")
def fibonacci(n):
    if n < 1:
        return None
    if n < 3:
        return 1
    
    elem_1 = elem_2 = 1
    hasil_jumlah = 0 #untuk menampung hasil dari penjumlahan 2 elemen
    
    # Perulangan dimulai dari 3 sampai n+1 karena suku 1 & 2 sudah diketahui
    for i in range(3, n + 1):
        hasil_jumlah = elem_1 + elem_2 
        elem_1 = elem_2   #Tukar elemen: elem_1 jadi yang lama
        elem_2 = hasil_jumlah    #Tukar elemen: elem_2 jadi yang baru
        
    return hasil_jumlah

#test
for i in range(1, 10):
    print(i, "->", fibonacci(i))

# soal no 11
print("\noutput no 11: ")
print("-------------------------")
def faktorial_rekursif(n):
    if n < 0:
        return None
    if n < 2:
        return 1
    return n * faktorial_rekursif(n-1)


n = int(input("Masukkan nilai yang ingin di faktorialkan: "))
print(str(n) + "! =", faktorial_rekursif(n))


# soal no 12
print("\noutput no 12: ")
print("-------------------------")
def fibonacci_rekursif(n):
    if n < 1:
        return None
    if n < 3:
        return 1
    return fibonacci_rekursif(n - 1) + fibonacci_rekursif(n - 2)


for n in range(1, 10):
    print(n, "->", fibonacci_rekursif(n))

