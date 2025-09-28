# Membuat list daftar buah
buah_favorit = ["apel", "jeruk", "mangga", "pisang"]
# Membaca semua data
print("Semua buah:", buah_favorit)

# Membaca sebagian data (slicing)
print("3 buah pertama:", buah_favorit[:3])
print("Buah dari index 2 sampai 4:", buah_favorit[2:5])

# Mencari data
if "mangga" in buah_favorit:
    print("Mangga ada di daftar!")