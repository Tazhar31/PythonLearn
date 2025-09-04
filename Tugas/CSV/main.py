import csv
import pandas as pd
from tabulate import tabulate

df = pd.read_csv("keuangan.csv")
      
print("<<<=====================SEMUA DATA=======================>>>")
print(tabulate(df, headers="keys", tablefmt="psql"))

with open('keuangan.csv', newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    data = list(reader)

print("<<<==================TOTAL PENGELUARAN===================>>>")
total_pengeluaran = df["Jumlah"].sum()
print(f"\nTotal Pengeluaran: {total_pengeluaran}")

#  mas kan kemaren ane sakit
#  jadi gak sempet ngirim tugas
#  kira" masih bisa kepilih gak?
#  ane kelompok B

kategori_total = {}
for row in data:
    kategori = row['Kategori']
    jumlah = int(row['Jumlah'])
    if kategori in kategori_total:
        kategori_total[kategori] += jumlah
    else:
        kategori_total[kategori] = jumlah

print("\n<<<====TOTAL PENGELUARAN PER KATEGORI====>>>")
kategori_total = df.groupby("Kategori")["Jumlah"].sum()
print(tabulate(kategori_total.reset_index(), headers="keys", tablefmt="psql", showindex=False))


print("<<<====DATA PENGELUARAN====>>>")

max_pengeluaran = max(int(row['Jumlah']) for row in data)
for row in data:
    if int(row['Jumlah']) == max_pengeluaran:
        print(
            "Pengeluaran Untuk keterangan Terbesar: ", f"{row['Tanggal']} | {row['Keterangan']} | {row['Kategori']} | {row['Jumlah']}"
        )
pengeluaran_terbesar = kategori_total.idxmax()
jumlah_terbesar = kategori_total.max()
print(f"\nKategori dengan pengeluaran terbesar: {pengeluaran_terbesar} ({jumlah_terbesar})")

pengeluaran_per_hari = df.groupby("Tanggal")["Jumlah"].sum()
rata_per_hari = pengeluaran_per_hari.mean()
print(f"\nRata-rata pengeluaran per hari: {rata_per_hari:.2f}")
print("<<<========================ooooooo========================>>>")





    