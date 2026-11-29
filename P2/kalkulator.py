# kalkulator.py
# Tugas 3: menampilkan hasil ketujuh operator aritmatika

# Input
a = int(input("Angka 1: "))
b = int(input("Angka 2: "))

# Proses
tambah = a + b
kurang = a - b
kali = a * b
bagi = a / b
bagi_bulat = a // b
sisa_bagi = a % b
pangkat = a ** b

# Output
print(f"{a} + {b} = {tambah}")
print(f"{a} - {b} = {kurang}")
print(f"{a} * {b} = {kali}")
print(f"{a} / {b} = {bagi}")
print(f"{a} // {b} = {bagi_bulat}")
print(f"{a} % {b} = {sisa_bagi}")
print(f"{a} ** {b} = {pangkat}")
