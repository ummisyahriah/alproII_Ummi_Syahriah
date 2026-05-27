# soal no 1
print("output no 1: ")
print("-------------------------")
# membuat tuple dulu ya pren
afro_group = ("alfin", "farhan", "taohid", "ummi")
#tampilkan 
print(afro_group)

# soal no 2
print("\noutput no 2: ")
print("-------------------------")
# membuat tuple dulu ya pren
afro_group = ("alfin", "farhan", "taohid", "ummi")
#menggunakan  
print(afro_group[0])
print(afro_group[-1])
print(afro_group[1:-1])
print(afro_group[:])

print(f"member of group is {', '.join(afro_group)}")

# soal no 4
print("\noutput no 4: ")
print("-------------------------")
#tambah ah tuplenya 
afro_group = ("alfin", "farhan", "taohid", "ummi")
magic_number = (11, 97, 5, 3, 26)

#fungsi len()
jumlah_afgroup = len(afro_group)
len_manur = len(magic_number)
print(f"jumlah member afro group itu {jumlah_afgroup} orang")
print(f"jumlah magic number itu, ada {len_manur} number")

#operator (+) dan (*)
mn = magic_number + (7, 15, 1)
ag = afro_group + ("iqbal", )
pn = mn * 2

print(f"new magic number{mn}")
print(f"membernya nambah jadi ada{ag}")
print(f"kalo dikali jadinya {pn}")
print("True/False, 5 berada di varibel mn?", 5 in mn)
print("True/False, 'jamal' berada di varibel ag?", "jamal" in ag)
print("True/Flase 'ummi' tidak ada di varibel afro_group?", "ummi" not in afro_group)

# soal no 5print
print("\noutput no 5: ")
print("-------------------------")
#simultan pada tuple 
x, y = 1, 2

var = 123
t1 = (1, )
t2 = (2,)
t3 = (3, var)
t1, t2, t3 = t2, t3, t1
print(t1, t2, t3)

# soal no 6
print("\noutput no 6: ")
print("-------------------------")
# membuat dictionary dan tampilkan 
afro_group = {"alfin":"male", "farhan":"male", "taohid":"male", "ummi":"female"}
nilai_alpro = {"alfin":"90", "farhan":"90", "taohid":"90", "ummi":"90"}
dictionary = { }
print(afro_group)
print(nilai_alpro)
print(dictionary)

# soal no 7
print("\noutput no 7: ")
print("-------------------------")
# mengakses isi dictionary 
afro_group = {"alfin":"male", "farhan":"male", "taohid":"male", "ummi":"female"}
nilai_alpro = {"alfin":"90", "farhan":"90", "taohid":"90", "ummi":"90"}
dictionary = { }
print("alfin is", afro_group['alfin'])
print("nilai alpro farhan adalah", nilai_alpro['farhan'])

# soal no 8
print("\noutput no 8: ")
print("-------------------------")
#method keys
dictionary = {"cat":"kucing", "dog":"anjing", "horse":"kuda"}
for kunci in dictionary.keys():
    print(kunci, "->", dictionary[kunci])

# soal no 9
print("\noutput no 9: ")
print("-------------------------")
# method values
dictionary = {"cat":"kucing", "dog":"anjing", "horse":"kuda"}
for indo in dictionary.values():
    print(indo)

# soal no 10
print("\noutput no 10: ")
print("-------------------------")
#method items()
rate_film = {"thrush":"8.5/10",
             "enola holmes":"9/10",
             "the school of good and evil":"9/10",
             "damsel":"8/10",
             "wednesday":"9/10"}
for film, rate in rate_film.items():
    print(film, "->", rate )

# soal no 11
print("\noutput no 11: ")
print("-------------------------")
# method update()
rate_film = {"thrush":"8.5/10",
            "enola holmes":"9/10",
            "the school of good and evil":"9/10",
            "damsel":"8/10",
            "wednesday":"9/10"}
rate_film.update({"a good girl's guilde to murder":"9/10"})
rate_film.update({"damsel":"9/10"})
print("Rekomendasi Film:")
for film, rating in rate_film.items():
    print(f"- {film.title()}: {rate}")

# soal no 12
print("\noutput no 12: ")
print("-------------------------")
# method popitem()
rate_film = {"thrush":"8.5/10",
            "enola holmes":"9/10",
            "the school of good and evil":"9/10",
            "damsel":"8/10",
            "wednesday":"9/10"}
rate_film.update({"a good girl's guilde to murder":"9/10"})
film_terakhir = rate_film.popitem()
print("film yang dihapus",film_terakhir)
print("rekomendasi film:")
for film, rating in rate_film.items():
    print(f"- {film.title()}: {rating}")

# soal no 13
print("\noutput no 13: ")
print("-------------------------")
# modifikasi dictionary
music = {"taruh":"wah mantap betul",
         "everything u are":"sksksk",
         "bicara":"asik ini asik",
         "j.p.a": "ah tidak mereun"}
# menambahkan nilai baru ke nilai yang sudah ada 
music['dia'] = 'alamak'
print("musik ni musik:")
for lagu, deskrip in music.items():
    print(f"Judul: {lagu} | {deskrip}")
# mengurutkan isi dictionary
print("\nsetelah diurutkan:")
for key in sorted(music.keys()):
    print(f"Judul:{key} | {music[key]}")
# apus item 
if 'bicara'in music:
    del music['bicara']
print("\nsetelah dihapus")
for lagu, deskrip in music.items():
    print(f"Judul: {lagu} | {deskrip}")

# soal no 14
print("\noutput no 14: ")
print("-------------------------")
dictionary = {"cat": "kucing", "dog": "anjing", "horse": "kuda"}

# Contoh mencoba akses key yang tidak ada
cari_kata = "bird"
# menangani exception
try:
    print(f"Bahasa Indonesia dari {cari_kata} adalah {dictionary[cari_kata]}")
except KeyError:
    print(f"Waduh pren, kata '{cari_kata}' gak ada di dictionary kita.")

# soal no 15
print("\noutput no 15: ")
print("-------------------------")
# tuple
afro_group = ("alfin", "farhan", "taohid", "ummi")
#multiple exception
try:
    afro_group.append("iqbal") 
    del afro_group[0] 

except AttributeError:
    print("Error: Tuple gak punya fitur 'append', pren!")
except TypeError:
    print("Error: Tuple gak bisa dihapus isinya secara langsung!")
except Exception as e:
    print(f"Ada error lain: {e}")

print("-------------------------")
print("Program tetap berjalan meskipun ada error tadi.")
