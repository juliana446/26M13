# kasir.py
# Tugas 1: kasir dengan diskon yang diketik pengguna dalam persen

# Input
nama = input("Nama barang: ")
harga = int(input("Harga satuan: "))
jumlah = int(input("Jumlah beli: "))
persen = float(input("Diskon (%): "))

# Proses
total = harga * jumlah
diskon = total * persen / 100
bayar = total - diskon

# Output
print(f"{nama} x{jumlah}")
print(f"Total  : Rp{total:,.0f}")
print(f"Diskon : Rp{diskon:,.0f}")
print(f"Bayar  : Rp{bayar:,.0f}")
