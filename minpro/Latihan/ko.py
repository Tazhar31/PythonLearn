peserta = int(input("Masukkan nama peserta: "))
list = []

for i in range(0, peserta):
    nama = input("Masukkan nama peserta : ")
    list.append(nama)

print("Daftar peserta:", list)