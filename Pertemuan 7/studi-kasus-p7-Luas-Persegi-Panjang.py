def rumusLuasPersegiPanjang(panjang, lebar):
    return int(panjang * lebar)

print("Masukkan Dalam Jumlah cm")
panjang = int(input("Masukkan Panjang: "))
lebar = int(input("Masukkan Lebar: "))

print("=" *22)
print("Luas Persegi Panjang =", rumusLuasPersegiPanjang(panjang, lebar), "cm²")
