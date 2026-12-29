"""
Modul manajemen barang Warmindo.
Mengelola data barang menggunakan dictionary dan menyimpan data ke CSV.
"""

import csv
import os

FILE_BARANG = "data_barang.csv"
FIELDNAMES = ["kode", "nama", "harga", "stok"]


def siapkan_file_barang():
    """Membuat file CSV dan data awal jika file belum tersedia."""
    if not os.path.exists(FILE_BARANG):
        data_awal = [
            {"kode": "B001", "nama": "Indomie Goreng", "harga": 3500, "stok": 50},
            {"kode": "B002", "nama": "Indomie Soto", "harga": 3500, "stok": 40},
            {"kode": "B003", "nama": "Telur", "harga": 2500, "stok": 30},
            {"kode": "B004", "nama": "Es Teh", "harga": 3000, "stok": 25},
            {"kode": "B005", "nama": "Aqua", "harga": 4000, "stok": 20},
            {"kode": "B006", "nama": "Kopi Sachet", "harga": 2000, "stok": 35},
            {"kode": "B007", "nama": "Nasi Putih", "harga": 4000, "stok": 20},
        ]
        simpan_barang(data_awal)


def muat_barang():
    """Membaca CSV dan mengembalikan list berisi dictionary barang."""
    siapkan_file_barang()
    daftar = []
    try:
        with open(FILE_BARANG, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for baris in reader:
                daftar.append({
                    "kode": baris["kode"],
                    "nama": baris["nama"],
                    "harga": int(baris["harga"]),
                    "stok": int(baris["stok"]),
                })
    except (OSError, ValueError, KeyError) as error:
        print(f"Gagal membaca data barang: {error}")
    return daftar


def simpan_barang(daftar):
    """Menyimpan seluruh data barang ke CSV."""
    try:
        with open(FILE_BARANG, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(daftar)
        return True
    except OSError as error:
        print(f"Gagal menyimpan data barang: {error}")
        return False


def tampilkan_barang(daftar=None):
    """Menampilkan daftar barang dalam bentuk tabel sederhana."""
    if daftar is None:
        daftar = muat_barang()

    if not daftar:
        print("\nBelum ada data barang.")
        return

    print("\n" + "=" * 76)
    print(f"{'KODE':<8}{'NAMA BARANG':<25}{'HARGA':>18}{'STOK':>12}")
    print("-" * 76)
    for barang in daftar:
        print(
            f"{barang['kode']:<8}{barang['nama']:<25}"
            f"{format_rupiah(barang['harga']):>18}{barang['stok']:>12}"
        )
    print("=" * 76)


def format_rupiah(nilai):
    return "Rp" + f"{nilai:,}".replace(",", ".")


def tambah_barang():
    daftar = muat_barang()
    print("\n--- TAMBAH BARANG ---")
    kode = input("Kode barang: ").strip().upper()
    if not kode or any(item["kode"] == kode for item in daftar):
        print("Kode kosong atau sudah digunakan.")
        return

    nama = input("Nama barang: ").strip()
    if not nama:
        print("Nama barang tidak boleh kosong.")
        return

    try:
        harga = int(input("Harga (angka): "))
        stok = int(input("Stok awal: "))
        if harga <= 0 or stok < 0:
            raise ValueError
    except ValueError:
        print("Harga harus lebih dari 0 dan stok tidak boleh negatif.")
        return

    daftar.append({"kode": kode, "nama": nama, "harga": harga, "stok": stok})
    if simpan_barang(daftar):
        print("Barang berhasil ditambahkan.")


def ubah_barang():
    daftar = muat_barang()
    print("\n--- UBAH BARANG ---")
    kode = input("Masukkan kode barang: ").strip().upper()
    for barang in daftar:
        if barang["kode"] == kode:
            print(f"Barang ditemukan: {barang['nama']}")
            nama_baru = input("Nama baru (Enter = tetap): ").strip()
            harga_baru = input("Harga baru (Enter = tetap): ").strip()
            stok_baru = input("Stok baru (Enter = tetap): ").strip()
            try:
                if nama_baru:
                    barang["nama"] = nama_baru
                if harga_baru:
                    nilai = int(harga_baru)
                    if nilai <= 0:
                        raise ValueError
                    barang["harga"] = nilai
                if stok_baru:
                    nilai = int(stok_baru)
                    if nilai < 0:
                        raise ValueError
                    barang["stok"] = nilai
            except ValueError:
                print("Input harga/stok tidak valid. Perubahan dibatalkan.")
                return
            if simpan_barang(daftar):
                print("Data barang berhasil diperbarui.")
            return
    print("Kode barang tidak ditemukan.")


def hapus_barang():
    daftar = muat_barang()
    kode = input("\nKode barang yang akan dihapus: ").strip().upper()
    hasil = [barang for barang in daftar if barang["kode"] != kode]
    if len(hasil) == len(daftar):
        print("Kode barang tidak ditemukan.")
    elif simpan_barang(hasil):
        print("Barang berhasil dihapus.")


def cari_barang_linear(daftar, kata_kunci):
    """Linear Search: memeriksa barang satu per satu berdasarkan kode/nama."""
    kata_kunci = kata_kunci.lower()
    hasil = []
    for barang in daftar:
        if kata_kunci in barang["kode"].lower() or kata_kunci in barang["nama"].lower():
            hasil.append(barang)
    return hasil


def menu_pencarian():
    kata = input("\nMasukkan kode atau nama barang: ").strip()
    hasil = cari_barang_linear(muat_barang(), kata)
    if hasil:
        tampilkan_barang(hasil)
    else:
        print("Barang tidak ditemukan.")


def bubble_sort_stok(daftar):
    """Bubble Sort: mengurutkan barang dari stok paling sedikit."""
    hasil = daftar.copy()
    n = len(hasil)
    for i in range(n):
        for j in range(0, n - i - 1):
            if hasil[j]["stok"] > hasil[j + 1]["stok"]:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
    return hasil


def menu_urutkan_stok():
    print("\n--- BARANG DARI STOK PALING SEDIKIT ---")
    tampilkan_barang(bubble_sort_stok(muat_barang()))


def menu_manajemen_barang():
    while True:
        print("\n===== MANAJEMEN BARANG =====")
        print("1. Lihat semua barang")
        print("2. Tambah barang")
        print("3. Ubah barang")
        print("4. Hapus barang")
        print("5. Cari barang (Linear Search)")
        print("6. Urutkan stok (Bubble Sort)")
        print("0. Kembali")
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tampilkan_barang()
        elif pilihan == "2":
            tambah_barang()
        elif pilihan == "3":
            ubah_barang()
        elif pilihan == "4":
            hapus_barang()
        elif pilihan == "5":
            menu_pencarian()
        elif pilihan == "6":
            menu_urutkan_stok()
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak tersedia. Silakan coba lagi.")
