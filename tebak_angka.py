"""Program Tebak Angka
Praktikum Kecerdasan Buatan - Pertemuan 1"""

import random      #Library 1: generate angka acak
import statistics  #Library 2: hitung statistik tebakan

print("=== Game Tebak Angka ===")
print("Tebak angka antara 1 sampai 100\n")

#STRUKTUR DATA - List menyimpan semua tebakan
riwayat_tebakan = []

# Library random: generate angka rahasia
angka_rahasia = random.randint(1, 100)
kesempatan = 7

#STRUKTUR KONTROL - Perulangan while
while kesempatan > 0:
    print(f"Kesempatan tersisa: {kesempatan}")
    tebakan = int(input("Tebakan kamu: "))

    # Simpan tebakan ke list
    riwayat_tebakan.append(tebakan)

    #STRUKTUR KONTROL - Percabangan if/elif/else
    if tebakan < angka_rahasia:
        print("Terlalu kecil!\n")
    elif tebakan > angka_rahasia:
        print("Terlalu besar!\n")
    else:
        print(f"\nTebakan benar! Angkanya adalah {angka_rahasia}")
        print(f"Kamu berhasil dalam {len(riwayat_tebakan)} tebakan!")
        break

    kesempatan -= 1

if tebakan != angka_rahasia:
    print(f"\nGame over! Angka rahasianya adalah {angka_rahasia}")

#STRUKTUR DATA - Tampilkan riwayat dari list
print(f"\nRiwayat tebakan kamu: {riwayat_tebakan}")

#Library statistics: analisis tebakan
if len(riwayat_tebakan) > 1:
    print(f"Rata-rata tebakan : {statistics.mean(riwayat_tebakan):.1f}")
    print(f"Tebakan tertinggi : {max(riwayat_tebakan)}")
    print(f"Tebakan terendah  : {min(riwayat_tebakan)}")