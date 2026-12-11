# KKA OOP Python
**Nama:** Lorenzo Putra Pahargyan  
**Kelas:** XI RPL 6  
**Mata Pelajaran:** KKA

## Praktikum 1: Class dan Object

### Tujuan
Memahami konsep class, object, constructor, atribut, dan method dalam Python.

### Analisis
Ketika nilai `hero1.hp` diubah menjadi 500, nilai HP Layla yang sebelumnya 100 akan berubah menjadi 500. Hal ini terjadi karena atribut `hp` masih bisa diakses dan diubah secara langsung dari luar class. Perubahan tersebut hanya memengaruhi objek `hero1`, bukan objek lainnya.

### Output
Program berhasil menampilkan informasi Hero Layla dan Zilong, kemudian menampilkan perubahan HP Layla menjadi 500.

---

## Praktikum 2: Interaksi Antar Objek

### Tujuan
Memahami cara objek berinteraksi dengan objek lainnya menggunakan method.

### Analisis
Parameter `lawan` menggunakan seluruh objek agar method `serang()` dapat mengakses atribut dan method milik objek tersebut, seperti nama dan HP. Jika hanya menggunakan string nama, program tidak dapat langsung memanggil method `diserang()` milik lawan.

### Output
Layla dan Zilong berhasil saling menyerang. HP masing-masing hero berkurang sesuai dengan damage yang diterima.

---

## Praktikum 3: Inheritance

### Tujuan
Memahami konsep pewarisan atribut dan method dari class induk ke class turunan.

### Analisis

**1. Apa yang terjadi jika `super().__init__(name, hp, attack_power)` dihapus?**

Program akan mengalami `AttributeError` karena atribut seperti `name`, `hp`, dan `attack_power` belum dibuat pada objek Mage. Hal ini terjadi karena constructor dari class induk tidak dipanggil.

**2. Apa peran fungsi `super()`?**

Fungsi `super()` digunakan untuk memanggil method dari class induk. Dalam program ini, `super().__init__()` membantu class Mage menggunakan constructor Hero sehingga atribut dari class induk dapat digunakan.

### Output
Eudora berhasil menggunakan serangan biasa dan skill Fireball kepada Balmond. Damage Fireball menghasilkan dua kali kekuatan serangan biasa.

---

## Praktikum 4: Encapsulation

### Tujuan
Memahami cara melindungi atribut menggunakan encapsulation, getter, dan setter.

### Analisis

**1. Apakah nilai HP muncul atau error ketika menggunakan `hero1._Hero__hp`?**

Nilai HP tetap muncul karena Python menggunakan teknik Name Mangling. Atribut `__hp` secara internal diubah menjadi `_Hero__hp`. Namun, akses secara langsung seperti ini tidak disarankan.

**2. Apa yang terjadi jika validasi Setter dihapus dan HP diubah menjadi -100?**

Nilai HP akan berubah menjadi -100 karena tidak ada validasi yang membatasi nilai tersebut. Setter penting untuk menjaga integritas data agar HP tetap berada dalam batas yang ditentukan.

### Output
HP berhasil dibatasi agar tidak kurang dari 0 dan tidak lebih dari 1000. Atribut private juga dapat diakses melalui teknik Name Mangling.

---

## Praktikum 5: Abstraction dan Interface

### Tujuan
Memahami konsep abstraction menggunakan abstract class dan abstract method.

### Analisis

**1. Apa yang terjadi jika method `serang()` dihapus dari class Hero?**

Program akan mengalami `TypeError` karena class Hero belum mengimplementasikan semua abstract method yang diwajibkan oleh GameUnit. Akibatnya, objek Hero tidak dapat dibuat.

**2. Apa yang terjadi jika membuat objek langsung dari GameUnit?**

Program akan mengalami `TypeError` karena GameUnit merupakan abstract class yang tidak dapat dibuat menjadi objek secara langsung.

### Output
Class Hero dan Monster berhasil menjalankan method `info()` dan `serang()` sesuai implementasi masing-masing.

---

## Praktikum 6: Polymorphism

### Tujuan
Memahami konsep polymorphism, yaitu penggunaan method dengan nama yang sama tetapi memiliki perilaku berbeda.

### Analisis

**1. Apa yang terjadi setelah menambahkan class Healer?**

Program tetap berjalan tanpa perlu mengubah perulangan `for`. Hal ini karena class Healer memiliki method `serang()` sendiri sehingga dapat dipanggil seperti objek lainnya.

**2. Apa keuntungan polymorphism?**

Polymorphism membuat program lebih fleksibel dan mudah dikembangkan. Berbagai objek dapat menggunakan method yang sama dengan perilaku yang berbeda tanpa perlu membuat perulangan khusus untuk setiap objek.

**3. Apa yang terjadi jika nama method Archer diubah menjadi `tembak_panah()`?**

Program akan mengalami `AttributeError` ketika perulangan memanggil `serang()` pada objek Archer. Hal ini terjadi karena nama method tersebut sudah berubah sehingga tidak sesuai dengan pemanggilan pada perulangan.

### Output
Mage, Archer, Fighter, dan Healer berhasil menjalankan method `serang()` dengan perilaku masing-masing.

---

## Kesimpulan

Melalui keenam praktikum ini, saya mempelajari konsep dasar Object-Oriented Programming (OOP) menggunakan Python, mulai dari class dan object, interaksi antar objek, inheritance, encapsulation, abstraction, hingga polymorphism. Konsep-konsep tersebut membantu membuat program lebih terstruktur, fleksibel, dan mudah dikembangkan.