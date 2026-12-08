import numpy as np

# ---------- BAGIAN NUMPY ----------
def catat_bolos(data_bolos, index_mhs, jumlah=1):
    data_bolos[index_mhs] += jumlah

def gunakan_kuota(data_kuota, index_mhs, pemakaian_gb):
    # kuota tidak boleh kurang dari 0
    data_kuota[index_mhs] = max(0, data_kuota[index_mhs] - pemakaian_gb)

JUMLAH_MHS = 5
catatan_bolos = np.zeros(JUMLAH_MHS, dtype=int)
kuota_gb = np.full(JUMLAH_MHS, 10)

catat_bolos(catatan_bolos, 2, 3)   # mhs 2 bolos 3x
catat_bolos(catatan_bolos, 0)      # mhs 0 bolos 1x
gunakan_kuota(kuota_gb, 0, 3)      # mhs 0 pakai 3 GB

print("Bolos :", catatan_bolos)
print("Kuota :", kuota_gb)


# ---------- BAGIAN FORWARD CHAINING ----------
aturan = [
    ({"baterai_habis", "lampu_indikator_mati"}, "laptop_tidak_bisa_hidup"),
    ({"laptop_tidak_bisa_hidup"}, "perlu_dicas"),
    ({"perlu_dicas", "charger_rusak"}, "ganti_charger"),
]

def forward_chaining(fakta_awal, aturan):
    fakta = set(fakta_awal)          # salinan, fakta awal tidak berubah
    langkah = 1
    ada_fakta_baru = True

    while ada_fakta_baru:
        ada_fakta_baru = False
        for nomor, (kondisi, kesimpulan) in enumerate(aturan, start=1):
            if kondisi.issubset(fakta) and kesimpulan not in fakta:
                fakta.add(kesimpulan)
                print(f"Langkah {langkah}: Aturan {nomor} {sorted(kondisi)} -> '{kesimpulan}'")
                ada_fakta_baru = True
                langkah += 1
    return fakta

# beberapa kasus uji
kasus = [
    {"perlu_dicas", "baterai_habis"},
    {"baterai_habis", "lampu_indikator_mati"},
    {"perlu_dicas", "charger_rusak"},
]

for f in kasus:
    print("\nFakta awal :", sorted(f))
    hasil = forward_chaining(f, aturan)
    print("Fakta akhir:", sorted(hasil))