import ranking

data = input("Masukkan daftar nilai (pisahkan dengan spasi): ")

nilai = [float(x) for x in data.split()]

print("Daftar nilai:", nilai)
print("Urutan nilai (descending):", ranking.urutkan_nilai(nilai))
print("Nilai tertinggi:", ranking.nilai_tertinggi(nilai))
print("Nilai terendah:", ranking.nilai_terendah(nilai))
