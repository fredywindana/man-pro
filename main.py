
print("=== PROGRAM KASIR SEDERHANA ===")

nama_barang = input("Masukkan nama barang: ")
harga = int(input("Masukkan harga barang: "))
jumlah = int(input("Masukkan jumlah barang: "))

total = harga * jumlah

print("\n=== STRUK PEMBELIAN ===")
print("Nama barang:", nama_barang)
print("Harga:", harga)
print("Jumlah:", jumlah)
print("Total pembayaran: Rp", total)

print("Terima kasih sudah berbelanja!")
