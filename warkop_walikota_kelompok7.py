# ==============================================================================
# PROYEK AKHIR KELOMPOK â€” MATA KULIAH STRUKTUR DATA (PYTHON)
# SISTEM KASIR & MANAJEMEN ANTREAN DAPUR "WARKOP WALIKOTA"
# ==============================================================================
# KELOMPOK 7 â€” SPESIFIKASI ALGORITMA (TABEL 4):
#   - Modul 1 (Katalog Menu)  : Circular Singly Linked List + count_nodes() & cari_termahal()
#   - Modul 2 (Antrean Dapur) : Priority Queue (Pesanan semua Makanan diproses setelah Minuman)
#   - Modul 3 (Undo & Struk)  : Stack Manual (Undo) & Doubly Linked List (Struk)
#   - Modul 4 (Sorting & I/O) : Bubble Sort (Menu Nama Z-A) + Selection Sort (Omzet Terbesar)
#
# PEMBAGIAN MODUL ANGGOTA (TIM 2 ORANG):
#   - Hardiman (Front-Office & Input)     : Modul 1 + Modul 3 Bagian A (prefix: Hardiman / hardiman_)
#   - Aldiansyah (Dapur, Riwayat & Lap.)  : Modul 2 + Modul 3 Bagian B + Modul 4 (prefix: Aldiansyah / aldiansyah_)
# ==============================================================================


# ==============================================================================
# FUNGSI BANTU FORMAT & INPUT CLI (UMUM)
# ==============================================================================

def format_rupiah(nominal):
    """Memformat angka bulat menjadi string Rupiah tanpa library eksternal."""
    negatif = nominal < 0
    angka = -nominal if negatif else nominal
    teks = str(angka)
    hasil = ""
    hitung = 0
    i = len(teks) - 1
    while i >= 0:
        if hitung > 0 and hitung % 3 == 0:
            hasil = "." + hasil
        hasil = teks[i] + hasil
        hitung += 1
        i -= 1
    if negatif:
        return "-Rp " + hasil
    return "Rp " + hasil


def input_int(pesan, minimal=None, maksimal=None):
    """Meminta input bilangan bulat valid dari pengguna."""
    while True:
        mentah = input(pesan).strip()
        if mentah == "":
            print("[!] Input tidak boleh kosong.")
            continue
        valid = True
        idx = 0
        if mentah[0] == "-":
            if len(mentah) == 1:
                valid = False
            idx = 1
        while idx < len(mentah) and valid:
            if mentah[idx] < "0" or mentah[idx] > "9":
                valid = False
            idx += 1
        if not valid:
            print("[!] Harap masukkan angka bulat yang valid.")
            continue
        nilai = int(mentah)
        if minimal is not None and nilai < minimal:
            print(f"[!] Nilai minimal adalah {minimal}.")
            continue
        if maksimal is not None and nilai > maksimal:
            print(f"[!] Nilai maksimal adalah {maksimal}.")
            continue
        return nilai


def input_teks_wajib(pesan):
    """Meminta input teks non-kosong dari pengguna."""
    while True:
        nilai = input(pesan).strip()
        if nilai == "":
            print("[!] Input tidak boleh kosong.")
            continue
        return nilai


def input_kategori():
    """Meminta pilihan kategori menu: Minuman atau Makanan."""
    while True:
        print("Pilih Kategori: [1] Minuman  [2] Makanan")
        pilih = input("Pilihan kategori (1/2): ").strip()
        if pilih == "1":
            return "Minuman"
        if pilih == "2":
            return "Makanan"
        print("[!] Pilihan tidak valid. Ketik 1 atau 2.")


# ==============================================================================
# MODUL 1 & MODUL 3 BAGIAN A â€” HARDIMAN
# Modul 1  : Katalog Menu & Stok via Circular Singly Linked List
#            (+ count_nodes & cari_termahal)
# Modul 3A : Fitur Undo Item via Stack Manual
# ==============================================================================

class HardimanMenuNode:
    """Node Circular Singly Linked List untuk menyimpan data satu item menu."""

    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.stok = stok
        self.next = None


class HardimanMenuLinkedList:
    """
    [KHUSUS KELOMPOK 7]
    Circular Singly Linked List manual (tail.next == head) dengan
    method wajib count_nodes() dan cari_termahal().
    """

    def __init__(self):
        self.head = None
        self.tail = None
        self.hardiman_inisialisasi_menu_awal()

    def hardiman_inisialisasi_menu_awal(self):
        """Memuat 4 data master menu awal ke dalam Circular Singly Linked List."""
        self.hardiman_tambah_menu(104, "Kopi Susu Gula Aren", "Minuman", 15000, 10)
        self.hardiman_tambah_menu(102, "Es Teh Tarik", "Minuman", 12000, 8)
        self.hardiman_tambah_menu(107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5)
        self.hardiman_tambah_menu(101, "Jalangkote (isi 3)", "Makanan", 10000, 12)

    def hardiman_cari_menu(self, kode):
        """Mencari node menu pada Circular Singly Linked List dengan kondisi berhenti di head."""
        if self.head is None:
            return None
        curr = self.head
        while True:
            if curr.kode == kode:
                return curr
            curr = curr.next
            if curr == self.head:
                break
        return None

    def hardiman_tambah_menu(self, kode, nama, kategori, harga, stok):
        """Menambahkan node baru ke Circular Singly Linked List dan menjaga tail.next == head."""
        if self.hardiman_cari_menu(kode) is not None:
            return False
        node_baru = HardimanMenuNode(kode, nama, kategori, harga, stok)
        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
            node_baru.next = self.head
        else:
            node_baru.next = self.head
            self.tail.next = node_baru
            self.tail = node_baru
        return True

    def hardiman_kurangi_stok(self, kode, jumlah):
        """Mengurangi stok menu secara real-time saat kasir memasukkan item."""
        node = self.hardiman_cari_menu(kode)
        if node is None or jumlah <= 0 or node.stok < jumlah:
            return False
        node.stok -= jumlah
        return True

    def hardiman_kembalikan_stok(self, kode, jumlah):
        """Mengembalikan stok menu saat item dibatalkan (Undo / batal pesan)."""
        node = self.hardiman_cari_menu(kode)
        if node is None or jumlah <= 0:
            return False
        node.stok += jumlah
        return True

    def hardiman_count_nodes(self):
        """
        [KHUSUS KELOMPOK 7]
        Menghitung jumlah node aktif pada Circular Singly Linked List.
        """
        if self.head is None:
            return 0
        hitung = 0
        curr = self.head
        while True:
            hitung += 1
            curr = curr.next
            if curr == self.head:
                break
        return hitung

    def hardiman_cari_termahal(self):
        """
        [KHUSUS KELOMPOK 7]
        Mencari node menu dengan harga tertinggi pada Circular Singly Linked List.
        """
        if self.head is None:
            return None
        termahal = self.head
        curr = self.head.next
        while curr != self.head:
            if curr.harga > termahal.harga:
                termahal = curr
            curr = curr.next
        return termahal

    def hardiman_tampilkan_katalog(self):
        """Menampilkan seluruh katalog menu pada Circular Singly Linked List."""
        print("\n" + "=" * 72)
        print("KATALOG MENU WARKOP WALIKOTA (CIRCULAR SINGLY LINKED LIST - KELOMPOK 7)")
        print("=" * 72)
        if self.head is None:
            print("(Katalog menu kosong)")
            print("=" * 72)
            return
        print(f"{'Kode':<6} {'Nama Menu':<26} {'Kategori':<10} {'Harga':<14} {'Stok':<6}")
        print("-" * 72)
        curr = self.head
        while True:
            status_stok = f"{curr.stok} porsi" if curr.stok > 0 else "HABIS (0)"
            print(
                f"{curr.kode:<6} {curr.nama:<26} {curr.kategori:<10} "
                f"{format_rupiah(curr.harga):<14} {status_stok:<6}"
            )
            curr = curr.next
            if curr == self.head:
                break
        print("-" * 72)
        print(f"Tautan Circular: tail ([{self.tail.kode}]).next -> head ([{self.tail.next.kode}])")
        print("=" * 72)
