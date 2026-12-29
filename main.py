"""
Program utama Aplikasi Kasir dan Manajemen Stok Warung Warmindo.
Jalankan file ini dari terminal VS Code dengan: python main.py
"""

from manajemen_barang import siapkan_file_barang, menu_manajemen_barang
from transaksi import proses_transaksi, tampilkan_riwayat


def tampilkan_menu_utama():
    print("\n" + "=" * 48)
    print("     APLIKASI KASIR WARUNG UMKM WARMINDo")
    print("=" * 48)
    print("1. Manajemen barang dan stok")
    print("2. Transaksi kasir")
    print("3. Lihat riwayat transaksi")
    print("0. Keluar")


def main():
    siapkan_file_barang()
    while True:
        tampilkan_menu_utama()
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            menu_manajemen_barang()
        elif pilihan == "2":
            proses_transaksi()
        elif pilihan == "3":
            tampilkan_riwayat()
        elif pilihan == "0":
            print("Terima kasih. Program Warmindo selesai.")
            break
        else:
            print("Pilihan tidak valid. Masukkan angka 0 sampai 3.")


if __name__ == "__main__":
    main()
