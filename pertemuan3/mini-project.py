print("📝 CATATAN PRIBADI SAYA")
print("=" * 30)

# 1. DAFTAR MATA PELAJARAN (menggunakan LIST)
mata_pelajaran = ["Matematika", "Bahasa Indonesia", "IPA", "IPS"]
print("Mata pelajaran saya:", mata_pelajaran)

# 2. NILAI SAYA (menggunakan DICTIONARY)
nilai_saya = {"Matematika": 85, "Bahasa Indonesia": 90, "IPA": 78, "IPS": 88}

print("\nNilai saya:")
print("- Matematika:", nilai_saya["Matematika"])
print("- Bahasa Indonesia:", nilai_saya["Bahasa Indonesia"])
print("- IPA:", nilai_saya["IPA"])
print("- IPS:", nilai_saya["IPS"])

# 3. HITUNG RATA-RATA
total_nilai = (
    nilai_saya["Matematika"]
    + nilai_saya["Bahasa Indonesia"]
    + nilai_saya["IPA"]
    + nilai_saya["IPS"]
)
rata_rata = total_nilai / 4
print(f"\nTotal nilai: {total_nilai}")
print(f"Rata-rata: {rata_rata}")

# 4. DAFTAR TEMAN (menggunakan LIST berisi DICTIONARY)
teman_saya = []

# Teman pertama
teman1 = {"nama": "Andi", "kelas": "10A"}
teman_saya.append(teman1)

# Teman kedua
teman2 = {"nama": "Budi", "kelas": "10B"}
teman_saya.append(teman2)

# Teman ketiga
teman3 = {"nama": "Cici", "kelas": "10A"}
teman_saya.append(teman3)

print(f"\nSaya punya {len(teman_saya)} teman:")
print("1.", teman_saya[0]["nama"], "- Kelas", teman_saya[0]["kelas"])
print("2.", teman_saya[1]["nama"], "- Kelas", teman_saya[1]["kelas"])
print("3.", teman_saya[2]["nama"], "- Kelas", teman_saya[2]["kelas"])

# 5. MENCARI TEMAN SEKELAS
print("\nTeman yang sekelas dengan saya (10A):")
for teman in teman_saya:
    if teman["kelas"] == "10A":
        print("-", teman["nama"])

# 6. MENAMBAH TEMAN BARU
teman_baru = {"nama": "Dodi", "kelas": "10C"}
teman_saya.append(teman_baru)
print(f"\nSetelah tambah teman baru, saya punya {len(teman_saya)} teman!")

# 7. MEMPERBAIKI NILAI
print(f"\nNilai IPA lama: {nilai_saya['IPA']}")
nilai_saya["IPA"] = 85  # perbaiki nilai
print(f"Nilai IPA baru: {nilai_saya['IPA']}")

# Hitung rata-rata baru
total_baru = (
    nilai_saya["Matematika"]
    + nilai_saya["Bahasa Indonesia"]
    + nilai_saya["IPA"]
    + nilai_saya["IPS"]
)
rata_rata_baru = total_baru / 4
print(f"Rata-rata baru: {rata_rata_baru}")
