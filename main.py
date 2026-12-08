

def mean(nilaiUTS, nilaiUAS, nilaiTugas):
    """Function ini digunakan untuk menghitung rata-rata, perlu diperhatikan bahwa data yang diinput hanya 3 dan jika ingin ditambahkan inputan lain, silahkan disesuaikan"""
    return int((nilaiUTS + nilaiUAS + nilaiTugas) / 3)

def cek_angka(masuk):
    while True:
        try:
            nilai = float(input(masuk))
            if 0 <= nilai <= 100:
                return nilai
            else:
                print("Angka yang anda masukkan tidak valid") 
        except ValueError:
            print("Mohon masukkan Angka yang valid")

def cek_nim(cekNim):
    while True:
        try:
            nim = int(input(cekNim))
            return nim
        except ValueError:
            print("NIM Anda harus berupa Angka")
     
nama = input("Masukkan Nama Anda: ")
nim = cek_nim("Masukkan NIM Anda: ")
nilaiUTS = cek_angka("Masukkan Nilai UTS: ")
nilaiUAS = cek_angka("Masukkan Nilai UAS: ")
nilaiTugas = cek_angka("Masukkan Nilai UTS: ")
print("="*25)
print(f"Nama Anda: {nama}")
print(f"NIM Anda: {nim}")
print(f"Nilai UTS Anda: {nilaiUTS}")
print(f"Nilai UAS Anda: {nilaiUAS}")
print(f"Nilai Tugas Anda: {nilaiTugas}")
print("Nilai Rata Rata Anda:", mean(nilaiUTS, nilaiUAS, nilaiTugas))
print("="*25)
    

# while True:
#     try:
#         nilai = int(input("Masukkan Nilai: "))
#         if nilai < 0 or nilai > 101:
#             print("Nilai anda tidak valid, harap masukkan nilai 0 sampai 100")
#         else:
#             print(f"Nilai Tugas anda: {nilai}")
#             break
#     except ValueError:
#         print("Nilai harus berupa angka")