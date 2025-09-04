import json

print("<--======= Materi 10 =======-->")
#cari file rukun_islam.json dengan raw string   


rukun_file_path = r"C:\Users\Lenovo\Desktop\minpro\aMateriJSON\rukun_islam.json"
with open(rukun_file_path, 'r') as file_rukun:
    data_rukun = json.load(file_rukun)
    print(f"Judul:", data_rukun["judul"])
    print(f"Jumlah rukun:", data_rukun["jumlah_rukun"])
    print(f"Status jomblo:", data_rukun["status_jomblo"])
    print(f"Status menikah:", data_rukun["status_menikah"])
    print(f"Info tambahan:", data_rukun["ingfo"])
    
for rukun in data_rukun["rukun"]:
    print(f"->", rukun)
    #klo json pake load bukan read

print("<-==== load JSON selesai ====->")