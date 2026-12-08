

def mean(nilaiUTS, nilaiUAS, nilaiTugas):
    """Function ini digunakan untuk menghitung rata-rata, perlu diperhatikan bahwa data yang diinput hanya 3 dan jika ingin ditambahkan inputan lain, silahkan disesuaikan"""
    return int((nilaiUTS + nilaiUAS + nilaiTugas) / 3)

nama = input("Masukkan Nama Anda: ")
nim = input("Masukkan NIM Anda: ")
try:
    nilaiUTS = int(input("Masukkan Nilai UTS: "))
    nilaiUAS = int(input("Masukkan Nilai UAS: "))
    nilaiTugas = int(input("Masukkan Nilai Tugas: "))
except ValueError:
    print("Anda harus memasukkan Angka yang valid")

print("="*25)
print(f"Nama Anda: {nama}")
print(f"NIM Anda: {nim}")
print(f"Nilai UTS Anda: {nilaiUTS}")
print(f"Nilai UAS Anda: {nilaiUAS}")
print(f"Nilai Tugas Anda: {nilaiTugas}")
print("Nilai Rata Rata Anda:", mean(nilaiUTS, nilaiUAS, nilaiTugas))
print("="*25)