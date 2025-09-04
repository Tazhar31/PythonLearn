

print("<<<================<<<<>>>>================>>>")

#function 
print("--------------->contoh function<---------------")

def hello_world(nama):
    print("hai mas", nama)
    print("selamat datang di program ini")

hello_world("bilal")
hello_world("syahid")
hello_world("azmi")

print("<<<================<<<<>>>>================>>>")

#lambda
print("---------->Contoh penggunaan lambda<----------")

greeting = lambda name: f"hei, {name}!"
print(greeting("Bilal"))
print(greeting("Syahid"))
print(greeting("Azmi"))

print("<<<================<<<<>>>>================>>>")

#map()
print("------------>Conto penggunaan map<------------")
nilai_mentah = [19.8, 20.9, 32.9, 49.8, 97.9, 100.0, 88.9, 90.0, 99.55, 100.2]
nilai_dibulatkan = map(lambda x: round(x), nilai_mentah)
for nilai in nilai_dibulatkan:
    print(nilai)

print("<<<================<<<<>>>>================>>>")
#map() dengan input dari user
print("------------>Contoh penggunaan map dengan input dari user<------------")
nilai_mentah = input("Masukkan nilai-nilai (pisahkan dengan spasi): ").split()
nilai_dibulatkan = map(lambda x: round(float(x)), nilai_mentah) 
for nilai in nilai_dibulatkan:
    print(nilai)

#filter() untuk filter data siswa
print("------------>Contoh penggunaan filter<------------")
data_siswa = [
    {"nama": "Bilal", "nilai": 85},
    {"nama": "Syahid", "nilai": 90},
    {"nama": "Azmi", "nilai": 75},
    {"nama": "Rina", "nilai": 95},
    {"nama": "Doni", "nilai": 60}
]
siswa_lulus = filter(lambda siswa: siswa["nilai"] >= 75, data_siswa)
for siswa in siswa_lulus:
    print(f"{siswa['nama']} lulus dengan nilai {siswa['nilai']}")
print("<<<================<<<<>>>>================>>>")

#filter() dengan input dari user
print("------------>Contoh penggunaan filter dengan input dari user<------------")
# Filter data siswa

jumlah_siswa = int(input("Masukkan jumlah siswa: "))

berprestasi = []
perlu_bimbingan = []

batas_berprestasi = 75

for i in range(jumlah_siswa):
    print(f"\nData siswa ke-{i+1}:")
    nama = input("Nama: ")
    nilai = float(input("Nilai: "))

    if nilai >= batas_berprestasi:
        berprestasi.append((nama, nilai))
    else:
        perlu_bimbingan.append((nama, nilai))

print("\n=== Siswa Berprestasi ===")
for nama, nilai in berprestasi:
    print(f"{nama} - Nilai: {nilai}")

print("\n=== Siswa Perlu Bimbingan ===")
for nama, nilai in perlu_bimbingan:
    print(f"{nama} - Nilai: {nilai}")

print("<<<================<<<<>>>>================>>>") 
#sort()
print("------------>Contoh penggunaan sort<------------")
# Input jumlah siswa
# Input jumlah siswa
jumlah_siswa = int(input("Masukkan jumlah siswa: "))

# List penampung data
data_siswa = []

# Input data siswa
for i in range(jumlah_siswa):
    print(f"\nData siswa ke-{i+1}:")
    nama = input("Nama: ")
    nilai = float(input("Nilai: "))
    data_siswa.append((nama, nilai))

# Sorting berdasarkan nilai (tertinggi ke terendah)
data_siswa.sort(key=lambda x: x[1], reverse=True)

# Output hasil - pisah saat print
print("\n=== Siswa pinter ===")
for nama, nilai in data_siswa:
    if nilai >= 75:
        print(f"{nama} - Nilai: {nilai}")

print("\n=== Siswa bego ===")
for nama, nilai in data_siswa:
    if nilai < 75:
        print(f"{nama} - Nilai: {nilai}")

print("<<<================<<<<>>>>================>>>")