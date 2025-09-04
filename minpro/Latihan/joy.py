print("Materi 6 - Data structures and Functions")
print("<===============<<<<>>>>===============>")

# list -> [] -> berurutan, berubah, duplikat

daftar_makanan = [
    "nasi goreng", # index 0
    "sate", # index 1
    "mie ayam", # index 2
    "ayam penyet", # index 3
    "pecel lele", # index 4
    "nasi liwet", # index 5
]
print("Daftar makanan:", daftar_makanan)
print("Makanan pertama:", daftar_makanan[3])

print("<===============<<<<>>>>===============>")

daftar_makanan.append("nasi goreng kambing")  # menambah makanan
print("Daftar makanan setelah ditambah:", daftar_makanan)

print("<===============<<<<>>>>===============>")

daftar_makanan.remove("nasi liwet")  # menghapus makanan
print("Daftar makanan setelah dihapus:", daftar_makanan)


print("<===============<<<<>>>>===============>")
print("--<============<<<<-->>>>============>--")
# tuple -> () -> berurutan, tidak berubah, duplikat

print("Materi 6 - Tuple")
print("<===============<<<<>>>>===============>")
print("Daftar makanan:", daftar_makanan)
print("Makanan di list:", daftar_makanan[1:5])  # slicing list

print("<===============<<<<>>>>===============>")

daftar_makanan_tuple = tuple(daftar_makanan)
print("Daftar makanan dalam tuple:", daftar_makanan_tuple)
print("Makanan pertama dalam tuple:", daftar_makanan_tuple[0])

print("<===============<<<<>>>>===============>")

# menggabungkan list +

jajanan_ziyad = ["bakso", "cilok"]
jajanan_royyan = ["ayam bakar", "nasi uduk"]
gabungan_jajanan = jajanan_ziyad + jajanan_royyan

print("gabungan_jajanan: ", gabungan_jajanan)

print("<==========<<<>>>==========>")

# 

print("\n ")

# set -> {} -> tidak berurutan, berubah, tidak duplikat
# dict -> {} -> key:value