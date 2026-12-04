"""
Studi Kasus 2 - Mata Kuliah Berpikir Komputasional
Sistem Informasi Ketersediaan Meja Kantin (versi full ASCII)

Kelompok: [isi nama kelompok]
Anggota:
- [Nama] / [NPM] / bagian: class Cafeteria dan method-methodnya
- [Nama] / [NPM] / bagian: parsing input dan loop utama

Cara pakai: jalankan file ini (python studi_kasus_2_kantin_ascii.py),
lalu ketik kode meja seperti "a0", "b23", atau "c54" untuk menandai
meja itu terisi/kosong (toggle). Ketik "exit" untuk berhenti.
"""

import os

SYMBOL_EMPTY = "."
SYMBOL_OCCUPIED = "#"

# Kode warna ANSI: kosong memakai warna zonanya, terisi jadi abu-abu.
# Sama seperti mapping warna di versi tombol (A=merah, B=hijau, C=kuning).
COLOR_RESET = "\033[0m"
ZONE_COLOR = {"A": "\033[91m", "B": "\033[92m", "C": "\033[93m"}  # merah, hijau, kuning
COLOR_OCCUPIED = "\033[90m"  # abu-abu

if os.name == "nt":
    # Mengaktifkan dukungan ANSI di Command Prompt/PowerShell lama,
    # tanpa perlu menginstal library tambahan seperti colorama.
    os.system("")


class Cafeteria:
    """Merepresentasikan satu kantin dengan beberapa zona meja."""

    def __init__(self, total_tables, zone_capacity, full_threshold):
        # Data statis (Sub-CPMK 7): atribut dengan nama self-explaining
        self.total_tables = total_tables
        self.zone_capacity = zone_capacity       # dictionary: Sub-CPMK 7 (data dinamis)
        self.zone_names = list(zone_capacity.keys())
        self.full_threshold = full_threshold

        # table_zone: list berisi zona untuk setiap meja, penomoran global
        # (Sub-CPMK 7). Contoh: A = 0..19, B = 20..34, C = 35..59
        self.table_zone = []
        for zone in self.zone_names:
            self.table_zone += [zone] * zone_capacity[zone]

        self.table_status = [False] * total_tables  # False = kosong, True = terisi

    def toggle_table(self, command):
        """Membalik status satu meja berdasarkan kode seperti 'a0' atau 'b23'.

        Mengembalikan (berhasil, pesan) supaya pemanggil tahu apakah
        input valid, tanpa program langsung berhenti karena error.
        """
        command = command.strip().upper()
        if len(command) < 2 or not command[0].isalpha() or not command[1:].isdigit():
            return False, "Format salah. Contoh yang benar: a0, b23, c54."

        zone_letter = command[0]
        table_index = int(command[1:])

        if zone_letter not in self.zone_names:
            return False, f"Zona '{zone_letter}' tidak dikenal. Zona yang ada: {self.zone_names}."
        if table_index < 0 or table_index >= self.total_tables:
            return False, f"Nomor meja harus 0 sampai {self.total_tables - 1}."
        if self.table_zone[table_index] != zone_letter:
            return False, f"Meja {table_index} ada di Zona {self.table_zone[table_index]}, bukan {zone_letter}."

        self.table_status[table_index] = not self.table_status[table_index]
        new_state = "terisi" if self.table_status[table_index] else "kosong"
        return True, f"Meja {command} sekarang {new_state}."

    def count_occupancy(self):
        """Menghitung jumlah meja terisi per zona dan totalnya."""
        zone_occupied = {zone: 0 for zone in self.zone_names}
        total_occupied = 0
        for is_occupied, zone in zip(self.table_status, self.table_zone):
            if is_occupied:
                zone_occupied[zone] += 1
                total_occupied += 1
        return zone_occupied, total_occupied

    def find_best_zone(self, zone_occupied):
        """Mencari zona dengan jumlah kursi kosong terbanyak."""
        best_zone = self.zone_names[0]
        max_available = -1
        for zone in self.zone_names:
            available = self.zone_capacity[zone] - zone_occupied[zone]
            if available > max_available:
                max_available = available
                best_zone = zone
        return best_zone, max_available

    def print_ascii_grid(self, columns_per_row=5):
        """Menampilkan peta meja per zona dalam bentuk teks berwarna."""
        for zone in self.zone_names:
            zone_color = ZONE_COLOR[zone]
            print(f"\n{zone_color}Zona {zone}:{COLOR_RESET}")
            table_indexes = [i for i in range(self.total_tables) if self.table_zone[i] == zone]
            for row_start in range(0, len(table_indexes), columns_per_row):
                row_indexes = table_indexes[row_start:row_start + columns_per_row]
                cells = []
                for i in row_indexes:
                    if self.table_status[i]:
                        color, symbol = COLOR_OCCUPIED, SYMBOL_OCCUPIED
                    else:
                        color, symbol = zone_color, SYMBOL_EMPTY
                    cells.append(f"{color}[{zone}{i}:{symbol}]{COLOR_RESET}")
                print(" ".join(cells))

    def print_zone_table(self, zone_occupied):
        """Menampilkan status tiap zona dalam bentuk tabel teks."""
        print(f"\n{'Zona':<6}{'Kapasitas':<12}{'Terisi':<10}{'Tersedia':<10}")
        for zone in self.zone_names:
            capacity = self.zone_capacity[zone]
            occupied = zone_occupied[zone]
            print(f"{zone:<6}{capacity:<12}{occupied:<10}{capacity - occupied:<10}")

    def print_status(self):
        """Menampilkan peta meja, tabel zona, dan rekomendasi zona."""
        zone_occupied, total_occupied = self.count_occupancy()
        occupancy_ratio = total_occupied / self.total_tables

        self.print_ascii_grid()
        self.print_zone_table(zone_occupied)

        # Penyeleksian kondisi (Sub-CPMK 6)
        if occupancy_ratio > self.full_threshold:
            print("\nStatus: FULL - Please Wait")
        else:
            best_zone, max_available = self.find_best_zone(zone_occupied)
            print(f"\nMeja tersedia: {self.total_tables - total_occupied}")
            print(f"Rekomendasi: Zona {best_zone} ({max_available} kursi kosong)")


# Object dibuat dari class Cafeteria (Sub-CPMK 10)
kantin = Cafeteria(
    total_tables=60,
    zone_capacity={"A": 20, "B": 15, "C": 25},
    full_threshold=0.95,
)

print("Keterangan: '.' = kosong, '#' = terisi")
print("Ketik kode meja (misal a0, b23, c54) untuk toggle status, atau 'exit' untuk keluar.\n")

# ---------------------------------------------------------------
# Perulangan utama (Sub-CPMK 8): while dengan flag is_running,
# bukan while(True), supaya program bisa dihentikan dan dijalankan ulang
# ---------------------------------------------------------------
is_running = True
kantin.print_status()

while is_running:
    command = input("\nMasukkan kode meja (atau 'exit'): ").strip()

    if command.lower() == "exit":
        is_running = False
        continue

    success, message = kantin.toggle_table(command)
    print(message)

    if success:
        kantin.print_status()

print("\nProgram selesai.")
