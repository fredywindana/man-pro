
def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b == 0:
        return "Tidak bisa dibagi nol"
    return a / b

print("=== KALKULATOR SEDERHANA ===")
print("1. Penjumlahan")
print("2. Pengurangan")
print("3. Perkalian")
print("4. Pembagian")

pilihan = input("Pilih operasi (1-4): ")

a = float(input("Angka pertama: "))
b = float(input("Angka kedua: "))

if pilihan == "1":
    hasil = tambah(a, b)
elif pilihan == "2":
    hasil = kurang(a, b)
elif pilihan == "3":
    hasil = kali(a, b)
elif pilihan == "4":
    hasil = bagi(a, b)
else:
    hasil = "Pilihan tidak valid"

print("Hasil:", hasil)
