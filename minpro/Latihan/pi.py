import os
def clear_terminal():
    if os.name == 'nt':
        _ = os.system('cls')
    else:
        _ = os.system('clear') 
clear_terminal()

# apa ajalah yaaa
def sifat_teman_tabaek(nama, sifat):
   sifat_toxic = ["sombong", "jahat", "bego", "goblok", "ngeselin"]
   sifat_baik = ["baik", "ramah", "cerdas", "pintar", "menyenangkan"]
   if sifat in sifat_toxic:
       print(f"{nama} temen lu {sifat} ya, eehhh takootnyeee, mending di jauhin")
   elif sifat in sifat_baik:
       print(f"{nama} temen lu {sifat} juga yaa, gw juga mw temenan!!")
   else:
       print(f"{nama} bosenin dan gak ada yang spesial, jauh-jauh sono!!!!")

nama = input("Masukkan nama kamu: ")
sifat = input("Masukkan sifat teman kamu: ")
sifat_teman_tabaek(nama, sifat)
    