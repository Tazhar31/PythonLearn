import csv

print("<------Open CSV------>")
anime_file_path = r"C:\Users\Lenovo\Desktop\minpro\CSV\anime.csv"
data_anime = []
with open(anime_file_path, 'r') as file:
    baca_file_anime = csv.reader(file)
    for item_anime in baca_file_anime:
        data_anime.append(item_anime)

print("proses baca dan ekstrak")
print(f"data anime dari csv:",
       [data_anime])
