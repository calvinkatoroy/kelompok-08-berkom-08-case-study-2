# Kelompok 08 - Berkom 08 - Case Study 2

Sistem Informasi Ketersediaan Meja Kantin: Studi Kasus 2, Mata Kuliah Berpikir Komputasional.

## Buka di Google Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/calvinkatoroy/kelompok-08-berkom-08-case-study-2/blob/main/Kelompok_kelas.ipynb)

## Isi Repo

- `Kelompok_kelas.ipynb` — notebook untuk dikumpulkan (dijalankan di Colab).
- `studi_kasus_2_kantin_ascii.py` — sumber program yang sama, versi `.py` untuk dites lokal.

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

**Kelompok 08**

- [Nama] / [NPM] / bagian: class `Cafeteria` dan method-methodnya
- [Nama] / [NPM] / bagian: input, loop utama, dan tampilan ASCII berwarna
