import os

def clear_terminal():
    # Check the operating system
    if os.name == 'nt':  # For Windows
        _ = os.system('cls')
    else:  # For macOS and Linux
        _ = os.system('clear')

# Call the function to clear the terminal
clear_terminal()

data_dict = {
    "nama": "Amon",
    "umur": 20,
    "hobi": ["gaming", "coding", "anime"],
}

# len untuk menghitung jumlah panjang dictionary (jumlah key)
LENDICT = len(data_dict)
print("jumlah data dalam dictionary:", len(data_dict))
# .keys() untuk mengambil semua key dari dictionary
KEYDICT = data_dict.keys()
print("key dalam dictionary:", KEYDICT)
#mengecek apakah key ada dalam dictionary
key = input("Masukkan Key nya: ")

print("key yang akan dicek:", key)
if key in data_dict:
    print(f"key {key} ada dalam dictionary")
else:
    print(f"key {key} tidak ada dalam dictionary")

#mengubah value dari key tertentu
if key in data_dict: 
    new_value = input(f"Masukkan value baru untuk key {key}: ")
    data_dict[key] = new_value
    print(f"Value untuk key {key} telah diubah menjadi: {data_dict[key]}")
    print("Data dictionary setelah diubah:", data_dict)
else:
    print(f"Key {key} tidak ditemukan dalam dictionary.")