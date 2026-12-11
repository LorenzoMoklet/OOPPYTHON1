
from abc import ABC, abstractmethod


# Abstract Class
class KamarHotel(ABC):
    def __init__(self, nama, harga_dasar, stok):
        self.nama = nama
        self.__harga_dasar = harga_dasar
        self.__stok = stok

    # Getter
    def get_harga_dasar(self):
        return self.__harga_dasar

    def get_stok(self):
        return self.__stok

    # Setter stok dengan validasi
    def set_stok(self, stok_baru):
        if stok_baru < 0:
            print("Gagal! Stok kamar tidak boleh negatif.")
        else:
            self.__stok = stok_baru

    # Menambahkan stok
    def tambah_stok(self, jumlah):
        if jumlah < 0:
            print("Gagal! Penambahan stok tidak boleh negatif.")
        else:
            self.__stok += jumlah
            print(f"Stok {self.nama} berhasil ditambahkan.")

    @abstractmethod
    def tampilkan_detail(self):
        pass

    @abstractmethod
    def hitung_harga_total(self, jumlah_malam):
        pass


# Kamar Deluxe
class KamarDeluxe(KamarHotel):
    def __init__(self, harga_dasar, stok):
        super().__init__("Deluxe", harga_dasar, stok)
        self.fasilitas = "Private Pool"
        self.pajak = 0.10

    def tampilkan_detail(self):
        print("\n=== KAMAR DELUXE ===")
        print(f"Nama Kamar : {self.nama}")
        print(f"Fasilitas  : {self.fasilitas}")
        print(f"Harga Dasar: Rp{self.get_harga_dasar():,.0f}")
        print(f"Stok       : {self.get_stok()}")

    def hitung_harga_total(self, jumlah_malam):
        harga_per_malam = self.get_harga_dasar() * (1 + self.pajak)
        return harga_per_malam * jumlah_malam


# Kamar Standard
class KamarStandard(KamarHotel):
    def __init__(self, harga_dasar, stok):
        super().__init__("Standard", harga_dasar, stok)
        self.kapasitas = "2 Orang"
        self.pajak = 0.05

    def tampilkan_detail(self):
        print("\n=== KAMAR STANDARD ===")
        print(f"Nama Kamar : {self.nama}")
        print(f"Kapasitas  : {self.kapasitas}")
        print(f"Harga Dasar: Rp{self.get_harga_dasar():,.0f}")
        print(f"Stok       : {self.get_stok()}")

    def hitung_harga_total(self, jumlah_malam):
        harga_per_malam = self.get_harga_dasar() * (1 + self.pajak)
        return harga_per_malam * jumlah_malam


# Fungsi untuk memproses transaksi
def proses_transaksi(daftar_pesanan):
    total_pembayaran = 0

    print("\n========== STRUK PEMESANAN MYEDOTEL ==========")

    for kamar, jumlah_malam in daftar_pesanan:
        kamar.tampilkan_detail()

        subtotal = kamar.hitung_harga_total(jumlah_malam)

        print(f"Jumlah Malam : {jumlah_malam}")
        print(f"Subtotal     : Rp{subtotal:,.0f}")

        total_pembayaran += subtotal

    print("\n==============================================")
    print(f"TOTAL PEMBAYARAN: Rp{total_pembayaran:,.0f}")
    print("==============================================")


# Main Program
if __name__ == "__main__":
    # Membuat objek kamar
    deluxe = KamarDeluxe(1_500_000, 5)
    standard = KamarStandard(500_000, 10)

    # Menampilkan detail kamar
    deluxe.tampilkan_detail()
    standard.tampilkan_detail()

    # Menguji validasi stok
    print("\n=== UJI VALIDASI STOK ===")
    deluxe.tambah_stok(-2)

    # Membuat daftar pesanan
    daftar_pesanan = [
        (deluxe, 2),
        (standard, 1)
    ]

    # Memproses transaksi
    proses_transaksi(daftar_pesanan)
