# soal no 1
print("\noutput no 1: ")
print("------------------------")
my_list = [8, 10, 6, 2, 4] 
print("unsorted: ", my_list)
swapped = True 
while swapped:
    swapped = False 
    for i in range(len(my_list) - 1): 
        if my_list[i] > my_list[i + 1]: 
            swapped = True 
            my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i]

print("sorted: ", my_list) 

# soal no 2
print("\noutput no 2: ")
print("------------------------")
my_list = []
swapped = True
num = int(input("Masukkan panjang elemen list yang akan diurutkan: "))

for i in range(num):
    val = float(input("Masukkan elemen list: "))
    my_list.append(val)

while swapped:
    swapped = False
    for i in range(len(my_list) - 1):
        if my_list[i] > my_list[i + 1]:
            swapped = True
            my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i]
 
print("\nSorted:")
print(my_list)

# soal no 3
print("\noutput no 3: ")
print("------------------------")
my_list = [11, 9, 1, 5, 7]
my_list.sort()
print(my_list)


# soal no 4
print("\noutput no 4: ")
print("------------------------")
list = [11, 9, 1, 5, 7]
list.reverse()
print(list)


# soal no 5
print("\noutput no 5: ")
print("------------------------")
list_1 = [1]
list_2 = list_1
list_1[0] = 2
print(list_2)

# soal no 6
print("\noutput no 6: ")
print("------------------------")
my_list = [11, 7, 9, 5, 10]
new_list = my_list[0:3]
print(new_list)

# soal no 7
print("\noutput no 7: ")
print("------------------------")
my_list = [11, 7, 9, 5, 10]
new_list = my_list[0:-3]
print(new_list)

# soal no 8
print("\noutput no 8: ")
print("------------------------")
my_list = [11, 7, 9, 5, 10]
our_list = my_list[-4:5]
ur_list = my_list[-1:1]
print(our_list)
print(ur_list)


# soal no 9
print("\noutput no 9: ")
print("------------------------")
my_list = [11, 7, 9, 5, 10]
new_list = my_list[:5]
print(new_list)

# soal no 10
print("\noutput no 10: ")
print("------------------------")
my_list = [11, 7, 9, 5, 10]
new_list = my_list[2:]
print(new_list)


# soal no 11
print("\noutput no 11: ")
print("------------------------")
my_list = [11, 7, 9, 5, 10]
new_list = my_list[:]
print(new_list)


# soal no 12
print("\noutput no 12: ")
print("------------------------")
my_list = [11, 7, 9, 5, 10]
del my_list[0:3]
print(my_list)


# soal no 13
print("\noutput no 1: ")
print("------------------------")
my_list = [11, 7, 9, 5, 10]
del my_list[:]
print(my_list)


# soal no 14 ###############ERROR#####
print("\noutput no 14: ")
print("------------------------")
my_list = [11, 7, 9, 5, 10]
del my_list
print(my_list)

# soal no 15
print("\noutput no 15: ")
print("------------------------")
my_list =[11, 7, 9, 5, 10] 

print(5 in my_list)
print(12 in my_list)
print(20 in my_list)

# soal no 16
print("\noutput no 16: ")
print("------------------------")
my_list =[11, 7, 9, 5, 10] 

print(11 not in my_list)
print(12 not in my_list)
print(20 not in my_list)

# soal no 17
print("\noutput no 17: ")
print("------------------------")
my_list = [11, 9, 7, 10, 5, 2, 17, 15, 72]
largest = my_list[0]

for i in range(1, len(my_list)):
    if my_list[i] > largest:
        largest = my_list[i]

print(largest)

# soal no 18
print("\noutput no 1: ")
print("------------------------")
my_list = [11, 9, 7, 10, 5, 2, 17, 15, 72]
largest = my_list[0]

for i in my_list:
    if i > largest:
        largest = i

print(largest)


# soal no 19
print("\noutput no 1: ")
print("------------------------")
my_list = [11, 9, 7, 10, 5, 2, 17, 15, 72]
to_find = 10
found = False

for i in range(len(my_list)):
    found = my_list[i] == to_find
    if found:
        break

if found:
    print("Elemen ditemukan pada indeks ke-", i)
else:
    print("Tidak ada didalam list")


# soal no 20
print("\noutput no 1: ")
print("------------------------")
lotre = [3, 7, 11, 42, 34, 49]
lotre_diundi = [5, 9, 11, 42, 3, 49]
tebakanBenar = 0

for angka in lotre:
    if angka in lotre_diundi:
        tebakanBenar += 1
print(f"jumlah tebakan yang benar ", tebakanBenar)

# soal no 1
print("\noutput no 1: ")
print("------------------------")


# soal no 1
print("\noutput no 1: ")
print("------------------------")


# soal no 1
print("\noutput no 1: ")
print("------------------------")


# soal no 1
print("\noutput no 1: ")
print("------------------------")


# soal no 1
print("\noutput no 1: ")
print("------------------------")


# soal no 1
print("\noutput no 1: ")
print("------------------------")


# soal no 1
print("\noutput no 1: ")
print("------------------------")


# soal no 1
print("\noutput no 1: ")
print("------------------------")


# soal no 1
print("\noutput no 1: ")
print("------------------------")


# soal no 1
print("\noutput no 1: ")
print("------------------------")


# soal no 1
print("\noutput no 1: ")
print("------------------------")