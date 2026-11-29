# perkenalan.py
# Tugas 5: versi yang sudah diperbaiki
#
# Urutan error saat program asli dijalankan berulang kali:
# 1. SyntaxError: unterminated string literal (detected at line 1)
#    -> baris 1 lupa tanda kutip penutup
# 2. SyntaxError: '(' was never closed
#    -> baris 3 lupa kurung tutup
# 3. NameError: name 'Print' is not defined
#    -> baris 2 memakai huruf besar, seharusnya print

print("Halo, nama saya Andi")
print("Saya mahasiswa Manajemen Informatika")
print("Tahun depan saya berumur", 19 + 1)
