#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (the make.fun program/v1 harness output path).
Standard library only, no network, no files read outside this repo.
"""

import os

RECIPE = (
    "Donut 1 kg Tepung Protein Tinggi (24 donat)\n"
    "Bahan: tepung protein tinggi 1 kg, ragi instan 11 g, gula pasir 120 g, "
    "telur 4 butir, susu cair hangat 550 ml, mentega 80 g, garam 18 g.\n"
    "1. Campur tepung, ragi, gula, garam. Tambah telur dan susu 38 C, uleni "
    "12 menit sampai kalis elastis dan lolos windowpane. Masukkan mentega, "
    "uleni 8 menit.\n"
    "2. Istirahatkan 15 menit, proofing pertama 60 menit suhu ruang 28 C "
    "sampai mengembang 2x.\n"
    "3. Kempiskan, bentuk 24 donat, proofing kedua 40 menit sampai ringan "
    "mengembang.\n"
    "4. Goreng minyak 175 C, 90 detik tiap sisi sampai cokelat keemasan. "
    "Tiriskan di rak.\n"
    "Topping: (1) Glaze gula: 150 g gula halus + 3 sdm susu, celup selagi "
    "hangat. (2) Cokelat meses: lelehkan 150 g dark chocolate, taburi meses.\n"
    "Tips anti-gagal: (1) Jaga minyak 175 C, goreng sedikit-sedikit agar "
    "donat tidak berminyak. (2) Proofing sampai donat mengembang penuh dan "
    "ringan sebelum digoreng. (3) Jangan tambah tepung saat membentuk; olesi "
    "tangan minyak agar donat tetap lembut."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
