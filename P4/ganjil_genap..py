# ganjil_genap.py
# Tugas 1: menentukan bilangan ganjil atau genap

# Input
angka = int(input("Angka: "))

# Proses dan Output
# Sisa bagi 2 bernilai 0 berarti genap
if angka % 2 == 0:
    print(f"{angka} adalah bilangan genap")
else:
    print(f"{angka} adalah bilangan ganjil")
