# Proyek MyEdotel
**Nama:** Lorenzo Putra Pahargyan  
**Kelas:** XI RPL 6  
**Mata Pelajaran:** KKA

## 1. Deskripsi Proyek

MyEdotel merupakan program pemesanan kamar hotel sederhana menggunakan bahasa Python dengan konsep Object-Oriented Programming (OOP). Program ini menyediakan dua jenis kamar, yaitu Deluxe dan Standard, serta fitur untuk menampilkan detail kamar dan menghitung total biaya berdasarkan jumlah malam.

## 2. Fitur Program

- Membuat kamar Deluxe dan Standard.
- Menampilkan detail kamar, harga, fasilitas, dan stok.
- Mengatur stok kamar menggunakan setter.
- Menolak penambahan stok dengan nilai negatif.
- Menghitung biaya kamar beserta pajak.
- Memproses beberapa pesanan dalam satu transaksi.

## 3. Penerapan Konsep OOP

### A. Encapsulation

Encapsulation diterapkan dengan menggunakan atribut private `__harga_dasar` dan `__stok` pada class `KamarHotel`. Atribut tersebut diakses melalui getter dan stok diubah melalui setter yang memiliki validasi.

### B. Abstraction

Abstraction diterapkan menggunakan abstract class `KamarHotel` dengan dua abstract method, yaitu `tampilkan_detail()` dan `hitung_harga_total()`. Setiap class turunan wajib mengimplementasikan kedua method tersebut.

### C. Inheritance

Inheritance diterapkan ketika class `KamarDeluxe` dan `KamarStandard` mewarisi class `KamarHotel`. Keduanya menggunakan constructor dari class induk melalui `super()`.

### D. Polymorphism

Polymorphism diterapkan melalui method `tampilkan_detail()` dan `hitung_harga_total()` yang memiliki implementasi berbeda pada class Deluxe dan Standard. Fungsi `proses_transaksi()` dapat memproses kedua jenis kamar menggunakan method yang sama.

## 4. Ketentuan Harga

| Jenis Kamar | Harga Dasar | Pajak |
|---|---:|---:|
| Deluxe | Rp1.500.000 | 10% |
| Standard | Rp500.000 | 5% |

## 5. Pengujian Program

Pengujian dilakukan dengan beberapa langkah:

1. Membuat objek kamar Deluxe dan Standard.
2. Menampilkan detail setiap kamar.
3. Mencoba menambahkan stok dengan nilai negatif.
4. Memesan kamar Deluxe selama 2 malam.
5. Memesan kamar Standard selama 1 malam.
6. Menghitung total pembayaran dari seluruh pesanan.

## 6. Hasil Pengujian

Program berhasil menolak penambahan stok negatif dan memproses kedua pesanan.

Rincian pembayaran:

- Deluxe: 2 malam × Rp1.650.000 = Rp3.300.000.
- Standard: 1 malam × Rp525.000 = Rp525.000.

**Total pembayaran: Rp3.825.000.**

## 7. Kesimpulan

Melalui proyek MyEdotel, saya dapat menerapkan konsep Encapsulation, Abstraction, Inheritance, dan Polymorphism dalam sebuah program pemesanan kamar hotel. Program ini membantu memahami bagaimana konsep OOP digunakan untuk membuat program yang lebih terstruktur, fleksibel, dan mudah dikembangkan.