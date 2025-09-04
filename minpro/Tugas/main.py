import doa_harian

doa, arti = doa_harian.doa_tidur()

print("Doa Tidur:")
print(doa)
print("Arti:")
print(arti)
print()

doa, arti = doa_harian.doa_bangun()

print("Doa Bangun Tidur:")
print(doa)
print("Arti:")
print(arti)
print()

doa, arti = doa_harian.doa_makan()

print("Doa makan:")
print(doa)
print("Arti:")
print(arti)
print()

import bank

data = input("Masukkan daftar uang jajan (pisahkan dengan koma): ")

jajan = list(map(int, data.split(",")))

print("\nUang jajan awal:", jajan)

bonus = bank.tambah_bonus(jajan)
print("Setelah ditambah bonus 5000:", bonus)

boros = bank.filter_boros(jajan)
print("Uang jajan yang boros (>= 50000):", boros)
