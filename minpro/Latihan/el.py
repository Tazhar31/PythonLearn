import os

def clear_terminal():
    if os.name == 'nt':
        _ = os.system('cls')

clear_terminal()

def sapa_orang(nama):
    print("Hai!", nama, "selamat datang di spotify")

nama_orang = input("masukkan nama lu : ", )
sapa_orang(nama_orang)

perm = input("lu pengen premium gak? : ", )
if perm == ("mau", "mau dong", "boleh tuh", "boleh aja"):
    print("silahkan bayar di bawah")
    print("https://spotify.com/Qma3Ko98")
    print("nih link bayarnya, jangan lupa bayar ya!!!")
else :
    print("jajaja, ngarep lu bayar kocak, wajib!")
    print("bayar biar bisa dengerin ya!!!")
    print("https://spotify.com/Qma3Ko98")
    print("nih link bayarnya, jangan lupa bayar ya!!!")
    

print("<<<================<<<<>>>>================>>>")
