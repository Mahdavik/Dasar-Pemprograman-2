def mean(nilaiUTS, nilaiUAS, nilaiTugas):
    """Function ini digunakan untuk menghitung rata-rata, perlu diperhatikan bahwa data yang diinput hanya 3 dan jika ingin ditambahkan inputan lain, silahkan disesuaikan"""
    return int((nilaiUTS + nilaiUAS + nilaiTugas) / 3)

def input_nilai(prompt):
    """Meminta input nilai dan mengulang langsung jika tidak valid (bukan 0-100)"""
    while True:
        try:
            nilai = int(input(prompt))
            if 0 <= nilai <= 100:
                return nilai
            else:
                print("Nilai yang anda masukkan harus berupa angka 0 sampai 100")
        except ValueError:
            print("Anda harus memasukkan Angka yang valid")

# Program utama
nama = input("Masukkan Nama Anda: ")
nim = input("Masukkan NIM Anda: ")

# Setiap input langsung divalidasi satu per satu
nilaiUTS = input_nilai("Masukkan Nilai UTS: ")
nilaiUAS = input_nilai("Masukkan Nilai UAS: ")
nilaiTugas = input_nilai("Masukkan Nilai Tugas: ")

print("="*25)
print(f"Nama Anda: {nama}")
print(f"NIM Anda: {nim}")
print(f"Nilai UTS Anda: {nilaiUTS}")
print(f"Nilai UAS Anda: {nilaiUAS}")
print(f"Nilai Tugas Anda: {nilaiTugas}")
print("Nilai Rata Rata Anda:", mean(nilaiUTS, nilaiUAS, nilaiTugas))
print("="*25)
