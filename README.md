# Kelompok 08 - Berkom 08 - Case Study 2

Sistem Informasi Ketersediaan Meja Kantin: Studi Kasus 2, Mata Kuliah Berpikir Komputasional.

## Buka di Google Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/calvinkatoroy/kelompok-08-berkom-08-case-study-2/blob/main/Kelompok%2008_kelas%2008.ipynb)

## Isi Repo

- `Kelompok 08_kelas 08.ipynb` — notebook untuk dikumpulkan (dijalankan di Colab).

## Cara Pakai

Program mensimulasikan 3 zona kantin (A, B, C) berisi total 60 meja. Ketik kode meja seperti
`a0`, `b23`, atau `c54` untuk menandai meja itu terisi/kosong (toggle). Setiap toggle yang valid
langsung menampilkan ulang peta meja, tabel okupansi per zona, dan rekomendasi zona dengan kursi
kosong terbanyak. Ketik `exit` untuk berhenti.

## Pemetaan Sub-CPMK

| Sub-CPMK | Komponen | Implementasi |
|---|---|---|
| 5 | Input dari user | `input()` kode meja, divalidasi di `toggle_table` |
| 5 | Output rapi (tabel) | `print_zone_table` |
| 6 | Penyeleksian kondisi | `if occupancy_ratio > full_threshold` di `print_status` |
| 7 | Data statis | `total_tables`, `full_threshold` |
| 7 | Data dinamis | `zone_capacity` (dict), `table_zone` (list) |
| 8 | Perulangan | `for` di setup & tampilan, `while is_running` di loop utama |
| 9 | Function dengan parameter | `toggle_table`, `count_occupancy`, `find_best_zone`, dst |
| 10 | OOP (opsional) | `class Cafeteria` dengan atribut dan method |

## Kelompok

**Kelompok 8**

- AISYAH AZZAHRAH PUTRIYASA / 2606792655 / Bagian: [belum diisi]
- DIAN HABIB MUSYADDAD / 2506645011 / Bagian: [belum diisi]
- Calvin Wirathama Katoroy / 2306242395 / Bagian: [belum diisi]
- MUHAMMAD BINTANG BERYLIANDRI / 2606792850 / Bagian: [belum diisi]
