from datetime import datetime

nama = input("Nama lengkap: ")
umur = int(input("Umur: "))
kelas = input("Kelas: ")
cita_cita = input("Cita-cita atau profesi impian: ")
hobi = input("Hobimu apa?: ")
waktu_belajar = input("Lebih suka belajar pagi atau malam?: ")

print("\n Pilih gaya digital kamu:")
print("1. Wibu (bau bawaang ihhhhh)")
print("2. Gamer (ingfokan party)")
print("3. K-Popers (fans plastikkk)")
print("4. Anak konten (widih content creator)")
print("5. Anak nongki (ingfo kan nongki-nongki)")

tipe = int(input("Masukkan angka pilihan kamu: "))

tambahan = ""
komentar = ""

if tipe == 1:
    tambahan = input("Siapa waifu atau husbando kamu?: ")
    komentar = print(f"ihhh wibuu! gapapa semangat dapetin si {tambahan}")

elif tipe == 2:
    tambahan = input("Game favorit kamu apa?: ")
    komentar = print(f"Wih, lauh jago main {tambahan} ya?. kerennyoooo!")

elif tipe == 3:
    tambahan = input("Siapa bias kamu?: ")
    komentar = print(f"{tambahan} ihh kpoppers aneh plastikkk rebus! tapi gapapa, semangat ya!")

elif tipe == 4:
    tambahan = input("Platform favorit kamu? TikTok? YouTube?: ")
    komentar = print(f"semangat ngonten di {tambahan}nya! jgn lupa tag gwejh ya @rfttha !")

elif tipe == 5:
    tambahan = input("Nongkrong paling sering di mana?: ")
    komentar = print(f"wihh. gw juga sering ke {tambahan}. kapan nongki bareng? ")

else:
    komentar = print("lu manusia apa mutant kudanil cirebon. iii takootnyeeee")

teman_bau = input("Apakah temen di samping lu bau? (ya/tidak): ").lower()
reaksi = ""
if teman_bau == "ya":
    reaksi = "ihh baunyooo temen lu gak mandi 1290 abad ya? "
else:
    reaksi = "nahh... gtu donkkk.. wangi kan enakk "

tahun_sekarang = datetime.now().year
tahun_lahir = tahun_sekarang - umur

print("\n===== PROFIL DIGITAL KAMU =====")
print(f"Nama: {nama}")
print(f"Umur: {umur} tahun")
print(f"Kelas: {kelas}")
print(f"Hobi: {hobi}")
print(f"Cita-cita: {cita_cita}")
print(f"Belajar paling enak pas: {waktu_belajar}")
print(f"Tahun lahir: {tahun_lahir}")

print("\n=== TIPE DIGITAL ===")
tipe_nama = ["Wibu", "Gamer", "K-Popers", "Anak Konten", "Anak Nongki"]
if 1 <= tipe <= 5:
    print(f"Tipe: {tipe_nama[tipe - 1]}")
else:
    print("Tipe: Tidak diketahui")
print(f"Info tambahan: {tambahan}")
print(f"Komentar: {komentar}")

print("\n=== FUN CHECK ===")
print(f"Teman sebelah bau? {teman_bau}")
print(reaksi)
print("\n================================")
