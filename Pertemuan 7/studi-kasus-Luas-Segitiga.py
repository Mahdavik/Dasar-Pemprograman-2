def rumusLuasSegitiga(alas, tinggi):
    return 0.5 * alas * tinggi

print("Masukkan dalam jumlah cm")
alas = float(input("Masukkan Alas: "))
tinggi = float(input("Masukkan Tinggi: ")) 

print("="*22)
print("Luas Segitiga adalah: ", rumusLuasSegitiga(alas, tinggi))