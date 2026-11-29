# konversi_suhu.py
# Tugas 2: mengubah suhu Celsius ke Fahrenheit, Reamur, dan Kelvin

# Input
celsius = float(input("Suhu (Celsius): "))

# Proses
fahrenheit = celsius * 9 / 5 + 32
reamur = celsius * 4 / 5
kelvin = celsius + 273.15

# Output
print(f"Fahrenheit : {fahrenheit}")
print(f"Reamur     : {reamur}")
print(f"Kelvin     : {kelvin}")
