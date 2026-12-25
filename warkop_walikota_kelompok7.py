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


class HardimanUndoNode:
    """Node Stack manual untuk menyimpan satu baris item pesanan yang diinput."""

    def __init__(self, kode_menu, nama_menu, kategori, harga_satuan, jumlah):
        self.kode_menu = kode_menu
        self.nama_menu = nama_menu
        self.kategori = kategori
        self.harga_satuan = harga_satuan
        self.jumlah = jumlah
        self.subtotal = harga_satuan * jumlah
        self.next = None


class HardimanUndoStack:
    """Stack manual (LIFO) berbasis pointer top untuk fitur Undo item kasir."""

    def __init__(self):
        self.top = None
        self.size = 0

    def hardiman_is_empty(self):
        """Memeriksa apakah stack keranjang kosong."""
        return self.top is None

    def hardiman_push_item(self, katalog, kode_menu, jumlah):
        """
        Memvalidasi stok, mengurangi stok di katalog secara real-time,
        lalu mendorong item ke puncak Stack (push).
        """
        menu = katalog.hardiman_cari_menu(kode_menu)
        if menu is None:
            return False, "Kode menu tidak ditemukan."
        if jumlah <= 0:
            return False, "Jumlah porsi harus lebih dari 0."
        if menu.stok < jumlah:
            return False, f"Stok tidak cukup. Sisa stok {menu.nama}: {menu.stok} porsi."
        if not katalog.hardiman_kurangi_stok(kode_menu, jumlah):
            return False, "Gagal mengurangi stok menu."
        node_baru = HardimanUndoNode(
            menu.kode, menu.nama, menu.kategori, menu.harga, jumlah
        )
        node_baru.next = self.top
        self.top = node_baru
        self.size += 1
        return True, (
            f"Berhasil tambah: {menu.nama} x{jumlah} "
            f"({format_rupiah(node_baru.subtotal)})."
        )

    def hardiman_pop_undo(self, katalog):
        """
        Mengeluarkan item terakhir dari puncak Stack (pop) dan
        mengembalikan stoknya ke katalog menu.
        """
        if self.top is None:
            return None
        node_keluar = self.top
        self.top = self.top.next
        node_keluar.next = None
        self.size -= 1
        katalog.hardiman_kembalikan_stok(node_keluar.kode_menu, node_keluar.jumlah)
        return node_keluar

    def hardiman_hitung_total_harga(self):
        """Menghitung total harga seluruh item di dalam stack keranjang."""
        total = 0
        curr = self.top
        while curr is not None:
            total += curr.subtotal
            curr = curr.next
        return total

    def hardiman_hitung_total_porsi(self):
        """Menghitung total porsi seluruh item di dalam stack keranjang."""
        total_porsi = 0
        curr = self.top
        while curr is not None:
            total_porsi += curr.jumlah
            curr = curr.next
        return total_porsi

    def hardiman_tampilkan_keranjang(self):
        """Menampilkan isi stack keranjang dari puncak (item terbaru) ke bawah."""
        print("\n--- KERANJANG PESANAN AKTIF (STACK TOP -> BOTTOM) ---")
        if self.top is None:
            print("(Keranjang masih kosong)")
            return
        curr = self.top
        urutan = 1
        while curr is not None:
            label_top = " <-- TOP (akan di-Undo jika pilih Undo)" if urutan == 1 else ""
            print(
                f"{urutan}. [{curr.kode_menu}] {curr.nama_menu} ({curr.kategori}) "
                f"x{curr.jumlah} = {format_rupiah(curr.subtotal)}{label_top}"
            )
            curr = curr.next
            urutan += 1
        print(
            f"Total Porsi: {self.hardiman_hitung_total_porsi()} | "
            f"Total Tagihan: {format_rupiah(self.hardiman_hitung_total_harga())}"
        )

    def hardiman_ekspor_dan_kosongkan(self):
        """
        Mengonversi isi Stack menjadi Singly Linked List AldiansyahItemNode
        dalam urutan input asli, lalu mengosongkan stack.
        """
        head_item = None
        while self.top is not None:
            node_stack = self.top
            self.top = self.top.next
            node_stack.next = None
            item_baru = AldiansyahItemNode(
                node_stack.kode_menu,
                node_stack.nama_menu,
                node_stack.kategori,
                node_stack.harga_satuan,
                node_stack.jumlah,
            )
            item_baru.next = head_item
            head_item = item_baru
        self.size = 0
        return head_item



# ==============================================================================
# MODUL 2 & MODUL 3 BAGIAN B — ALDIANSYAH
# Modul 2  : Antrean Dapur (Semua item Makanan diproses setelah Minuman selesai)
# Modul 3B : Riwayat Struk via Doubly Linked List (prev & next)
# ==============================================================================

class AldiansyahItemNode:
    """Node Linked List untuk menyimpan rincian item dalam satu pesanan/struk."""

    def __init__(self, kode_menu, nama_menu, kategori, harga_satuan, jumlah):
        self.kode_menu = kode_menu
        self.nama_menu = nama_menu
        self.kategori = kategori
        self.harga_satuan = harga_satuan
        self.jumlah = jumlah
        self.subtotal = harga_satuan * jumlah
        self.next = None


class AldiansyahPesanan:
    """Objek data transaksi pesanan pelanggan."""

    def __init__(self, nomor_struk, nama_pelanggan, items_head, total_porsi, total_harga):
        self.nomor_struk = nomor_struk
        self.nama_pelanggan = nama_pelanggan
        self.items_head = items_head
        self.total_porsi = total_porsi
        self.total_harga = total_harga
        self.status_dapur = "Menunggu di Dapur"
        self.keterangan_antrean = "Reguler"

    def aldiansyah_is_semua_makanan(self):
        """Mengembalikan True jika seluruh item dalam pesanan berkategori Makanan."""
        if self.items_head is None:
            return False
        curr = self.items_head
        while curr is not None:
            if curr.kategori != "Makanan":
                return False
            curr = curr.next
        return True


class AldiansyahQueueNode:
    """Node Linked List untuk Antrean Dapur."""

    def __init__(self, pesanan):
        self.pesanan = pesanan
        self.next = None


class AldiansyahAntreanDapur:
    """
    [KHUSUS KELOMPOK 7]
    Priority Queue berbasis Linked List (head & tail):
    Pesanan yang seluruh itemnya kategori Makanan diproses setelah
    pesanan yang mengandung Minuman selesai.
    """

    def __init__(self):
        self.head = None
        self.tail = None
        self.count = 0

    def aldiansyah_is_empty(self):
        """Memeriksa apakah antrean dapur kosong."""
        return self.head is None

    def aldiansyah_enqueue(self, pesanan):
        """
        Memasukkan pesanan ke antrean dapur:
        - Semua Makanan -> diletakkan di belakang (tail) setelah pesanan Minuman.
        - Mengandung Minuman -> diletakkan sebelum blok semua-Makanan (FIFO sesama Minuman).
        """
        node_baru = AldiansyahQueueNode(pesanan)
        semua_makanan = pesanan.aldiansyah_is_semua_makanan()
        pesanan.keterangan_antrean = (
            "Semua Makanan (Setelah Minuman)" if semua_makanan else "Prioritas Minuman"
        )

        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
            self.count += 1
            return

        if semua_makanan:
            self.tail.next = node_baru
            self.tail = node_baru
            self.count += 1
            return

        # Jika head adalah pesanan semua-Makanan, sisipkan pesanan Minuman di paling depan
        if self.head.pesanan.aldiansyah_is_semua_makanan():
            node_baru.next = self.head
            self.head = node_baru
            self.count += 1
            return

        # Sisipkan di belakang pesanan Minuman terakhir agar FIFO terjaga
        curr = self.head
        while curr.next is not None and not curr.next.pesanan.aldiansyah_is_semua_makanan():
            curr = curr.next
        node_baru.next = curr.next
        curr.next = node_baru
        if curr == self.tail:
            self.tail = node_baru
        self.count += 1

    def aldiansyah_dequeue(self):
        """Memproses dan mengeluarkan pesanan terdepan (head) dari antrean dapur."""
        if self.head is None:
            return None
        node_keluar = self.head
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        node_keluar.next = None
        self.count -= 1
        node_keluar.pesanan.status_dapur = "Selesai Disajikan"
        return node_keluar.pesanan

    def aldiansyah_peek(self):
        """Melihat pesanan paling depan tanpa menghapusnya dari antrean."""
        if self.head is None:
            return None
        return self.head.pesanan

    def aldiansyah_tampilkan_antrean(self):
        """Menampilkan seluruh antrean dapur dari head ke tail."""
        print("\n" + "=" * 72)
        print("ANTREAN DAPUR (KELOMPOK 7: SEMUA MAKANAN SETELAH MINUMAN SELESAI)")
        print("=" * 72)
        if self.head is None:
            print("(Antrean dapur kosong)")
            print("=" * 72)
            return
        curr = self.head
        posisi = 1
        while curr is not None:
            p = curr.pesanan
            print(
                f"{posisi}. Struk #{p.nomor_struk} | Pelanggan: {p.nama_pelanggan} | "
                f"Total: {p.total_porsi} porsi ({format_rupiah(p.total_harga)}) | "
                f"[{p.keterangan_antrean}]"
            )
            item_curr = p.items_head
            while item_curr is not None:
                print(f"     - {item_curr.nama_menu} ({item_curr.kategori}) x{item_curr.jumlah}")
                item_curr = item_curr.next
            curr = curr.next
            posisi += 1
        print("=" * 72)
