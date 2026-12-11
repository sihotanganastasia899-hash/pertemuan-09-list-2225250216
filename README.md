# UAS Bagian 01 – List dan Pengolahan Data Numerik

**Nama:** Cindhy Sherenita Sihotang  
**NIM:** 2225250216  
**Kelas:** 3F  
**Mata Kuliah:** Algoritma dan Pemrograman

## 1. Tujuan Program

Program ini dibuat untuk mengolah kumpulan data nilai mahasiswa menggunakan struktur data list pada Python. Program menerapkan operasi penambahan, penghapusan, pengurutan, pengaksesan indeks, serta pengolahan data numerik.

## 2. Struktur Folder

- `latihan/`: Berisi latihan 01 sampai 06 tentang dasar list, indeks, slicing, manipulasi, dan agregasi.
- `praktik/`: Berisi program utama `analisis_nilai_mahasiswa.py`.
- `README.md`: Berisi dokumentasi program.

## 3. Fitur Program

Program memiliki fitur berikut:

1. Menyimpan 10 data nilai mahasiswa dalam list.
2. Menghitung banyak data menggunakan `len()`.
3. Menghitung total nilai menggunakan `sum()`.
4. Menghitung rata-rata menggunakan fungsi `rata_rata()`.
5. Menentukan nilai minimum dan maksimum.
6. Memisahkan nilai lulus menggunakan fungsi `nilai_lulus()`.
7. Menambahkan data ke list hasil menggunakan `append()`.
8. Mengakses elemen pertama dan terakhir berdasarkan indeks.
9. Mengurutkan data menggunakan `sort()`.
10. Menghapus elemen menggunakan `remove()`.

## 4. Algoritma Program

1. Membuat fungsi untuk menghitung rata-rata.
2. Membuat fungsi untuk menentukan nilai yang memenuhi batas kelulusan.
3. Menyimpan 10 nilai mahasiswa dalam sebuah list.
4. Mengakses nilai pertama dan terakhir.
5. Menyalin list kemudian mengurutkan data.
6. Menyalin list kemudian menghapus salah satu elemen.
7. Menghitung jumlah, rata-rata, nilai minimum, dan maksimum.
8. Menampilkan jumlah mahasiswa yang lulus dan belum lulus.

## 5. Cara Menjalankan Program

Pastikan Python sudah terpasang. Jalankan perintah berikut dari folder utama repositori:

```bash
python praktik/analisis_nilai_mahasiswa.py
```

## 6. Contoh Data

```python
nilai = [78, 55, 90, 67, 60, 82, 45, 71, 88, 59]
```

## 7. Contoh Hasil Output

```text
Nilai pertama  : 78
Nilai terakhir : 59
Data terurut   : [45, 55, 59, 60, 67, 71, 78, 82, 88, 90]
Setelah hapus  : [78, 55, 90, 67, 60, 82, 71, 88, 59]
Banyak data    : 10
Total          : 695
Rata-rata      : 69.50
Minimum        : 45
Maksimum       : 90
Nilai lulus    : [78, 90, 67, 60, 82, 71, 88]
Jumlah lulus   : 7
Belum lulus    : 3
```

## 8. Kesimpulan

Melalui program ini, saya mempelajari penggunaan list Python untuk menyimpan dan mengolah data numerik. Saya juga memahami penggunaan fungsi bawaan Python dan operasi list untuk mempermudah pengolahan data.
