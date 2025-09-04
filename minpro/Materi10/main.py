import csv

print("<========= Materi 10 =========>")
#cari file note.txt dengan raw string
file_path = r"C:\Users\Lenovo\Desktop\minpro\Materi10\note.txt"
#open() -> membuka file
#mode 'r' -> read
file_catatan = open(file_path, 'r')
#read() -> membaca isi file
catatan = file_catatan.read()
print("Isi catatan:", catatan)
#close() -> menutup file
file_catatan.close()

print("<========= Materi 10 =========>")    

anime_file_path = r"C:\Users\Lenovo\Desktop\minpro\Materi10\anime.csv"
with open(anime_file_path, 'r') as file_anime:
    anime_reader = csv.reader(file_anime)
    list_anime = list(anime_reader)
print("Daftar Anime:")
for anime in list_anime:
    print(anime)

print("<========= Materi 10 =========>")

anime_baru = ["5", "Ethan", "Naruto", "Adventure", "9.2"]

with open(anime_file_path, 'a', newline='') as file_anime:
    anime_writer = csv.writer(file_anime)
    anime_writer.writerow(anime_baru)
print("Anime baru telah ditambahkan:", anime_baru)

print("<========= Materi 10 =========>")