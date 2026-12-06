"""
Tugas Praktikum Week 11
Topik: String Manipulation, Text Processing, Dictionary, Set, Function & Error Handling

Program CLI untuk membersihkan dan menganalisis ulasan pengguna aplikasi
sebelum data dimasukkan ke model NLP.
"""

# ============================================================
# VARIABEL GLOBAL
# ============================================================
kata_positif = {"keren", "bagus", "suka", "cepat", "membantu"}
kata_negatif = {"lambat", "jelek", "error", "rusak", "membosankan"}

# "Database" ulasan: berisi kalimat ulasan yang sudah dibersihkan
daftar_ulasan = []


# ============================================================
# FUNGSI BANTU
# ============================================================
def bersihkan_teks(teks):
    """Membersihkan teks: strip, lowercase, dan hapus tanda baca !, ?, ., ,"""
    teks = teks.strip()          # hapus spasi di awal/akhir
    teks = teks.lower()          # ubah ke huruf kecil
    teks = teks.replace("!", "")
    teks = teks.replace("?", "")
    teks = teks.replace(".", "")
    teks = teks.replace(",", "")
    return teks.strip()          # rapikan spasi sisa setelah tanda baca dihapus


def ambil_semua_kata():
    """Menggabungkan semua ulasan menjadi satu string, lalu memecahnya menjadi list kata."""
    teks_gabungan = " ".join(daftar_ulasan)
    return teks_gabungan.split()


def cek_data_ada():
    """Mengecek apakah sudah ada ulasan tersimpan. Mengembalikan True/False."""
    if len(daftar_ulasan) == 0:
        print("\n[!] Belum ada ulasan tersimpan. Silakan pilih menu 1 terlebih dahulu.")
        return False
    return True


def tampilkan_menu():
    """Menampilkan menu utama."""
    print("\n" + "=" * 45)
    print("   PEMROSES ULASAN APLIKASI (NLP PRE-PROCESSING)")
    print("=" * 45)
    print("1. Input & Validasi Ulasan")
    print("2. Analisis Sentimen Sederhana")
    print("3. Kata Paling Sering Muncul (Top 3)")
    print("4. Cek Keunikan Kata")
    print("5. Keluar")
    print("-" * 45)


# ============================================================
# FITUR 1: INPUT & VALIDASI ULASAN
# ============================================================
def input_ulasan():
    """Meminta input ulasan, membersihkannya, memvalidasi, lalu menyimpan ke list."""
    print("\n--- Fitur 1: Input & Validasi Ulasan ---")
    ulasan_mentah = input("Masukkan kalimat ulasan: ")

    ulasan_bersih = bersihkan_teks(ulasan_mentah)

    # Validasi: tidak boleh kosong setelah dibersihkan
    if ulasan_bersih == "":
        print("[ERROR] Ulasan kosong setelah dibersihkan. Data tidak disimpan.")
        return

    daftar_ulasan.append(ulasan_bersih)
    print("[OK] Ulasan berhasil disimpan.")
    print(f"Hasil cleaning : '{ulasan_bersih}'")
    print(f"Total ulasan   : {len(daftar_ulasan)}")


# ============================================================
# FITUR 2: ANALISIS SENTIMEN SEDERHANA
# ============================================================
def analisis_sentimen():
    """Menghitung skor positif & negatif dari seluruh ulasan, lalu menampilkan kesimpulan."""
    print("\n--- Fitur 2: Analisis Sentimen Sederhana ---")
    if not cek_data_ada():
        return

    skor_positif = 0
    skor_negatif = 0

    for ulasan in daftar_ulasan:
        kata_kata = ulasan.split()
        for kata in kata_kata:
            if kata in kata_positif:
                skor_positif += 1
            if kata in kata_negatif:
                skor_negatif += 1

    print(f"Skor positif : {skor_positif}")
    print(f"Skor negatif : {skor_negatif}")

    if skor_positif > skor_negatif:
        print("Hasil: Ulasan cenderung POSITIF")
    elif skor_negatif > skor_positif:
        print("Hasil: Ulasan cenderung NEGATIF")
    else:
        print("Hasil: Ulasan cenderung NETRAL (skor positif dan negatif sama)")


# ============================================================
# FITUR 3: KATA PALING SERING MUNCUL (WORD FREQUENCY)
# ============================================================
def kata_terpopuler():
    """Menghitung frekuensi kata dengan dictionary dan menampilkan Top 3."""
    print("\n--- Fitur 3: Kata Paling Sering Muncul ---")
    if not cek_data_ada():
        return

    daftar_kata = ambil_semua_kata()

    # Hitung frekuensi dengan dictionary (seperti materi Word Count)
    frekuensi = {}
    for kata in daftar_kata:
        if kata in frekuensi:
            frekuensi[kata] += 1
        else:
            frekuensi[kata] = 1

    # Urutkan dari yang paling sering muncul
    terurut = sorted(frekuensi.items(), key=lambda x: x[1], reverse=True)

    print("Top 3 kata terpopuler:")
    for peringkat, (kata, jumlah) in enumerate(terurut[:3], start=1):
        print(f"{peringkat}. '{kata}' -> {jumlah} kali")


# ============================================================
# FITUR 4: CEK KEUNIKAN KATA (SET)
# ============================================================
def cek_keunikan_kata():
    """Menampilkan total kata dan total kata unik dari seluruh ulasan."""
    print("\n--- Fitur 4: Cek Keunikan Kata ---")
    if not cek_data_ada():
        return

    daftar_kata = ambil_semua_kata()
    total_kata = len(daftar_kata)
    total_unik = len(set(daftar_kata))

    print(f"Total jumlah kata        : {total_kata}")
    print(f"Total jumlah kata unik   : {total_unik}")


# ============================================================
# FITUR 5: KELUAR
# ============================================================
def keluar():
    """Menampilkan pesan perpisahan."""
    print("\nTerima kasih sudah menggunakan program ini. Sampai jumpa!")


# ============================================================
# PROGRAM UTAMA (MENU BERULANG)
# ============================================================
def main():
    while True:
        tampilkan_menu()

        # Error handling: pilihan menu harus berupa angka
        try:
            pilihan = int(input("Pilih menu (1-5): "))
        except ValueError:
            print("[ERROR] Input tidak valid! Masukkan angka 1-5.")
            continue

        if pilihan == 1:
            input_ulasan()
        elif pilihan == 2:
            analisis_sentimen()
        elif pilihan == 3:
            kata_terpopuler()
        elif pilihan == 4:
            cek_keunikan_kata()
        elif pilihan == 5:
            keluar()
            break
        else:
            print("[ERROR] Pilihan tidak tersedia! Pilih angka 1-5.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram dihentikan oleh pengguna.")