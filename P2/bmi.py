# bmi.py
# Tugas 4: menghitung Indeks Massa Tubuh (BMI)

# Input
berat = float(input("Berat (kg): "))
tinggi = float(input("Tinggi (cm): "))

# Proses
# tinggi diubah ke meter dulu, karena itu dikurung
bmi = berat / (tinggi / 100) ** 2

# Output
print(f"BMI kamu: {bmi:.2f}")
