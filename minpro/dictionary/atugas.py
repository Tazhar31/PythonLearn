import os
def clear_terminal():
    if os.name == 'nt':
        _ = os.system('cls')
clear_terminal()

#Tantangan pertama
jumlah_piket = int(input("Masukinn jumlah yg piket: "))

orang_piket = []
for i in range(jumlah_piket):
    nama = input("Masukkan nama orang yang piket: ")
    orang_piket.append(nama)

print("jadwal piketnya : ")
for nama in orang_piket:
    print(f"- {nama}")

print("<<<================<<<<>>>>================>>>")
#Tantangan kedua : tuple rukun islam
rukun_islam = ("syahadat", "sholat", "zakat", "puasa", "haji")
print("Rukun Islam:")
for i, rukun in enumerate(rukun_islam, start=1):
    print(f"{i}. {rukun}")

print("<<<================<<<<>>>>================>>>")
#Tantangan ketiga : set kitab belajar
kitab_belajar = set()

jumlah_kitab = int(input("ada berapa kitab yg lu pelajarin? "))

for i in range(jumlah_kitab):
    kitab = input(f"Masukin nama kitab ke-{i+1}: ")
    kitab_belajar.add(kitab)   

print("\nNama-Nama kitab nya:")
for data in kitab_belajar:
    print("-",data)
print("<<<================<<<<>>>>================>>>")
#Tantangan keempat : dictionary data diri

data_diri = {}  
data_diri["nama"] = input("Masukkan nama kamu: ")
data_diri["umur"] = input("Masukkan umur kamu: ")
data_diri["hobi"] = input("Masukkan hobi kamu (pisahkan dengan koma): ").split(",")
print("\nData Diri:")
for key, value in data_diri.items():
    print(f"{key.capitalize()}: {value}")
print("<<<================<<<<>>>>================>>>")

bin(10)