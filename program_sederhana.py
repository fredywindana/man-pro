def cek_genap_ganjil(angka):
    if angka % 2 == 0:
        return "Genap"
    return "Ganjil"


if __name__ == "__main__":
    for i in range(1, 6):
        print(f"Angka {i} adalah {cek_genap_ganjil(i)}")