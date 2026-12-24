# Sistem Kasir & Antrean Dapur Warkop Walikota (CLI) — Kelompok 7

Proyek akhir (UAS) mata kuliah **Struktur Data (Python)** yang mengimplementasikan sistem kasir dan manajemen antrean dapur berbasis Command Line Interface (CLI) untuk **Warkop Walikota** sepenuhnya secara manual tanpa library eksternal, tanpa fungsi sorting bawaan (`.sort()`/`sorted()`), serta tanpa struktur data bawaan seperti `dict`, `set`, `deque`, `queue.Queue`, maupun `list.pop(0)`.

---

## Pembagian Tugas Tim (2 Orang)

| Anggota | Peran | Modul | Struktur Data & Algoritma | Prefix Class / Method |
| :--- | :--- | :--- | :--- | :--- |
| **Hardiman** | Front-Office & Input | Modul 1 (Katalog Menu) & Modul 3A (Undo Pesanan) | Circular Singly Linked List (`count_nodes()`, `cari_termahal()`) & Stack Manual (LIFO) | `Hardiman` / `hardiman_` |
| **Aldiansyah** | Dapur, Riwayat & Laporan | Modul 2 (Antrean Dapur), Modul 3B (Riwayat Struk), & Modul 4 (Sorting & I/O) | Priority Queue (Linked List), Doubly Linked List (`prev` & `next`), Bubble Sort, Selection Sort, & File I/O | `Aldiansyah` / `aldiansyah_` |

---

## Spesifikasi Teknis Kelompok 7

- **Modul 1 — Katalog Menu & Stok (`HardimanMenuLinkedList`)**
  - Menggunakan **Circular Singly Linked List** manual (`tail.next == head`).
  - Dilengkapi method wajib `hardiman_count_nodes()` (menghitung jumlah node menu aktif) dan `hardiman_cari_termahal()` (mencari menu dengan harga tertinggi).
  - Mendukung pencarian kode menu, penambahan menu baru, pengurangan stok real-time saat kasir input item, serta pengembalian stok saat item dibatalkan.
- **Modul 2 — Antrean Dapur (`AldiansyahAntreanDapur`)**
  - Menggunakan **Priority Queue** berbasis Linked List (`head` & `tail`).
  - Aturan prioritas Kelompok 7: pesanan yang seluruh itemnya berkategori **Makanan** diproses **setelah** pesanan yang mengandung **Minuman** selesai (dengan urutan FIFO tetap terjaga pada masing-masing kelompok prioritas).
- **Modul 3A — Undo Item Keranjang (`HardimanUndoStack`)**
  - Menggunakan **Stack Manual (LIFO)** berbasis pointer `top` untuk mencatat item pesanan aktif dan membatalkan item terakhir (`pop`) sekaligus mengembalikan stok ke katalog.
- **Modul 3B — Riwayat Struk Lunas (`AldiansyahRiwayatStrukDLL`)**
  - Menggunakan **Doubly Linked List** manual (`prev` & `next`) dengan pointer `current` untuk navigasi struk maju, mundur, ke awal (`head`), ke akhir (`tail`), dan ringkasan seluruh struk.
- **Modul 4 — Analitik, Sorting Manual & Laporan (`AldiansyahAnalitikLaporan`)**
  - **Bubble Sort** manual: mengurutkan daftar menu berdasarkan **Nama Z–A** (Descending).
  - **Selection Sort** manual: mengurutkan riwayat transaksi berdasarkan **Omzet Terbesar** (Descending).
  - **Tutup Kasir & Output File**: mencetak rekap harian dan menyimpannya ke file `laporan_warkop_walikota.txt`.

---

## Data Master Menu Awal

| Kode | Nama Menu | Kategori | Harga | Stok Awal |
| :--- | :--- | :--- | :--- | :--- |
| `104` | Kopi Susu Gula Aren | Minuman | Rp 15.000 | 10 porsi |
| `102` | Es Teh Tarik | Minuman | Rp 12.000 | 8 porsi |
| `107` | Pisang Epe Cokelat Keju | Makanan | Rp 18.000 | 5 porsi |
| `101` | Jalangkote (isi 3) | Makanan | Rp 10.000 | 12 porsi |

---

## Cara Menjalankan Program

Pastikan Python 3 sudah terpasang, lalu jalankan perintah berikut dari root folder proyek:

```bash
python warkop_walikota_kelompok7.py
```

Setelah menjalankan menu **7. TUTUP KASIR & Simpan Laporan**, file rekap akan otomatis dibuat di direktori kerja dengan nama `laporan_warkop_walikota.txt`.

---

## Rencana Commit Bertahap

1. **Inisialisasi Proyek (Setup Awal)**
   - `chore: inisialisasi struktur proyek dan README Kelompok 7`
2. **Kontribusi Hardiman (Modul 1 & Modul 3A)**
   - `feat(modul-1): implementasi Circular Singly Linked List katalog menu + count_nodes & cari_termahal`
   - `feat(modul-3a): implementasi Stack manual untuk fitur Undo kasir dan pembaruan stok real-time`
3. **Kontribusi Aldiansyah (Modul 2, Modul 3B & Modul 4)**
   - `feat(modul-2): implementasi Priority Queue antrean dapur (semua Makanan setelah Minuman)`
   - `feat(modul-3b): implementasi Doubly Linked List riwayat struk lunas dan navigasi prev/next`
   - `feat(modul-4): implementasi Bubble Sort (Nama Z-A), Selection Sort (Omzet Terbesar), dan export laporan_warkop_walikota.txt`
4. **Integrasi & Pengujian Akhir**
   - `test: verifikasi alur CLI kasir, antrean dapur, navigasi struk, dan file laporan akhir`
