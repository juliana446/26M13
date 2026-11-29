# konversi_waktu.py
# Tugas 5: mengubah jumlah detik menjadi jam, menit, dan detik

# Input
total_detik = int(input("Jumlah detik: "))

# Proses
jam = total_detik // 3600
sisa = total_detik % 3600
menit = sisa // 60
detik = sisa % 60

# Output
print(f"{jam} jam {menit} menit {detik} detik")
