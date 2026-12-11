def rata_rata(data):
    if len(data) == 0:
        return 0
    return sum(data) / len(data)

def nilai_lulus(data, batas=60):
    hasil = []
    for x in data:
        if x >= batas:
            hasil.append(x)
    return hasil

# Data nilai mahasiswa
nilai = [78, 55, 90, 67, 60, 82, 45, 71, 88, 59]
lulus = nilai_lulus(nilai)

# Mengakses data berdasarkan indeks
print(f"Nilai pertama  : {nilai[0]}")
print(f"Nilai terakhir : {nilai[-1]}")

# Mengurutkan data
data_urut = nilai.copy()
data_urut.sort()
print(f"Data terurut   : {data_urut}")

# Menghapus elemen
data_hapus = nilai.copy()
data_hapus.remove(45)
print(f"Setelah hapus  : {data_hapus}")

print(f"Data          : {nilai}")
print(f"Banyak data   : {len(nilai)}")
print(f"Total         : {sum(nilai)}")
print(f"Rata-rata     : {rata_rata(nilai):.2f}")
print(f"Minimum       : {min(nilai)}")
print(f"Maksimum      : {max(nilai)}")
print(f"Nilai lulus   : {lulus}")
print(f"Jumlah lulus  : {len(lulus)}")
print(f"Belum lulus   : {len(nilai) - len(lulus)}")
