"""
Modul transaksi kasir Warmindo.
Menghitung subtotal, diskon, PPN, pembayaran, dan menyimpan struk.
"""

from datetime import datetime
from manajemen_barang import muat_barang, simpan_barang, format_rupiah

FILE_RIWAYAT = "riwayat_transaksi.txt"
BATAS_DISKON_5 = 100000
BATAS_DISKON_3 = 50000
TARIF_PPN = 0.11  # Asumsi simulasi tugas; dapat diubah sesuai kebutuhan.


def hitung_total(keranjang):
    """Menghitung total transaksi; keranjang berupa list dictionary."""
    subtotal = sum(item["harga"] * item["jumlah"] for item in keranjang)

    if subtotal >= BATAS_DISKON_5:
        persen_diskon = 0.05
    elif subtotal >= BATAS_DISKON_3:
        persen_diskon = 0.03
    else:
        persen_diskon = 0

    diskon = int(subtotal * persen_diskon)
    dasar_ppn = subtotal - diskon
    ppn = int(dasar_ppn * TARIF_PPN)
    total = dasar_ppn + ppn

    return {
        "subtotal": subtotal,
        "persen_diskon": persen_diskon,
        "diskon": diskon,
        "ppn": ppn,
        "total": total,
    }


def simpan_riwayat(teks):
    """Menambahkan struk ke file TXT dengan mode append."""
    try:
        with open(FILE_RIWAYAT, mode="a", encoding="utf-8") as file:
            file.write(teks + "\n")
        return True
    except OSError as error:
        print(f"Gagal menyimpan riwayat transaksi: {error}")
        return False


def proses_transaksi():
    daftar_barang = muat_barang()
    keranjang = []

    if not daftar_barang:
        print("Data barang kosong. Tambahkan barang terlebih dahulu.")
        return

    print("\n===== TRANSAKSI KASIR WARMINDo =====")
    while True:
        print("\nDaftar barang:")
        for barang in daftar_barang:
            print(
                f"{barang['kode']} | {barang['nama']} | "
                f"{format_rupiah(barang['harga'])} | Stok: {barang['stok']}"
            )

        kode = input("\nMasukkan kode barang (0 untuk selesai): ").strip().upper()
        if kode == "0":
            break

        barang = next((item for item in daftar_barang if item["kode"] == kode), None)
        if barang is None:
            print("Kode barang tidak ditemukan.")
            continue

        try:
            jumlah = int(input("Jumlah beli: "))
            if jumlah <= 0:
                print("Jumlah harus lebih dari 0.")
                continue
        except ValueError:
            print("Jumlah harus berupa angka bulat.")
            continue

        sudah_dikeranjang = sum(
            item["jumlah"] for item in keranjang if item["kode"] == kode
        )
        sisa_stok = barang["stok"] - sudah_dikeranjang
        if jumlah > sisa_stok:
            print(f"Stok tidak cukup. Stok yang masih dapat dibeli: {sisa_stok}")
            continue

        item_keranjang = next(
            (item for item in keranjang if item["kode"] == kode), None
        )
        if item_keranjang:
            item_keranjang["jumlah"] += jumlah
        else:
            keranjang.append({
                "kode": barang["kode"],
                "nama": barang["nama"],
                "harga": barang["harga"],
                "jumlah": jumlah,
            })
        print("Barang ditambahkan ke keranjang.")

    if not keranjang:
        print("Transaksi dibatalkan karena keranjang kosong.")
        return

    hasil = hitung_total(keranjang)
    print("\n===== RINGKASAN BELANJA =====")
    for item in keranjang:
        nilai = item["harga"] * item["jumlah"]
        print(f"{item['nama']} x{item['jumlah']} = {format_rupiah(nilai)}")

    print("-" * 42)
    print(f"Subtotal       : {format_rupiah(hasil['subtotal'])}")
    print(f"Diskon ({hasil['persen_diskon']:.0%}) : {format_rupiah(hasil['diskon'])}")
    print(f"PPN 11%        : {format_rupiah(hasil['ppn'])}")
    print(f"TOTAL          : {format_rupiah(hasil['total'])}")

    try:
        bayar = int(input("Uang pembayaran: Rp"))
        if bayar < hasil["total"]:
            print("Uang pembayaran kurang. Transaksi dibatalkan.")
            return
    except ValueError:
        print("Pembayaran harus berupa angka bulat. Transaksi dibatalkan.")
        return

    kembalian = bayar - hasil["total"]

    # Kurangi stok hanya setelah pembayaran dinyatakan cukup.
    for item in keranjang:
        for barang in daftar_barang:
            if barang["kode"] == item["kode"]:
                barang["stok"] -= item["jumlah"]

    if not simpan_barang(daftar_barang):
        print("Stok tidak dapat disimpan. Transaksi dihentikan.")
        return

    waktu = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    baris = [
        "=" * 42,
        "             WARUNG WARMINDo",
        f"Waktu: {waktu}",
        "-" * 42,
    ]
    for item in keranjang:
        baris.append(
            f"{item['nama']} x{item['jumlah']} = "
            f"{format_rupiah(item['harga'] * item['jumlah'])}"
        )
    baris.extend([
        "-" * 42,
        f"Subtotal : {format_rupiah(hasil['subtotal'])}",
        f"Diskon   : {format_rupiah(hasil['diskon'])}",
        f"PPN      : {format_rupiah(hasil['ppn'])}",
        f"Total    : {format_rupiah(hasil['total'])}",
        f"Bayar    : {format_rupiah(bayar)}",
        f"Kembali  : {format_rupiah(kembalian)}",
        "=" * 42,
        "Terima kasih telah berbelanja!",
    ])
    struk = "\n".join(baris)
    print("\n" + struk)

    if simpan_riwayat(struk):
        print(f"Riwayat transaksi tersimpan di {FILE_RIWAYAT}.")


def tampilkan_riwayat():
    print("\n===== RIWAYAT TRANSAKSI =====")
    try:
        with open(FILE_RIWAYAT, mode="r", encoding="utf-8") as file:
            isi = file.read()
            if isi.strip():
                print(isi)
            else:
                print("Belum ada transaksi.")
    except FileNotFoundError:
        print("Belum ada file riwayat transaksi.")
    except OSError as error:
        print(f"Gagal membaca riwayat: {error}")
