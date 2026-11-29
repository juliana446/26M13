# Tugas Pertemuan 3: Git Dasar

Semua perintah di bawah sudah dijalankan berurutan di repository sungguhan. Repository hasil akhirnya ada di `pemdas_kunci_P3.zip` (termasuk folder `.git`, jadi riwayat commit bisa dicek dengan `git log`).

Kode hash commit di komputer mahasiswa **pasti berbeda**. Yang dinilai adalah jumlah commit, urutan, isi file, dan kualitas pesan commit.

---

## Tugas 1. Membuat repository pemdas

```bash
cd ~/pemdas
pwd
git init
# buat file .gitignore (lewat VS Code) berisi 3 baris di bawah
git add .gitignore
git commit -m "Tambah .gitignore"
git add P1
git commit -m "Tambah program pertemuan 1"
git add P2
git commit -m "Tambah 5 program tugas pertemuan 2"
git log --oneline
git status
```

Isi `.gitignore`:

```
__pycache__/
*.pyc
.vscode/
```

Hasil:

```
5e1ea03 Tambah 5 program tugas pertemuan 2
ad23a84 Tambah program pertemuan 1
22f86b4 Tambah .gitignore

On branch main
nothing to commit, working tree clean
```

**Yang dicek:** 3 commit terpisah dengan urutan .gitignore → P1 → P2, dan pesan diawali kata kerja.

---

## Tugas 2. Lima commit kecil

Contoh perbaikan: menambah komentar judul serta `# Input`, `# Proses`, `# Output` di setiap program P2. Ulangi untuk kelima file:

```bash
# setelah merapikan kasir.py di VS Code dan menyimpannya
git diff
git add P2/kasir.py
git commit -m "Tambah komentar Input, Proses, Output di kasir.py"
# ulangi untuk bmi.py, kalkulator.py, konversi_suhu.py, konversi_waktu.py
git log --oneline -5
```

Contoh `git diff` untuk kasir.py (baris `+` hijau = komentar yang ditambah):

```diff
+# kasir.py
+# Tugas 1: kasir dengan diskon yang diketik pengguna dalam persen
+
+# Input
 nama = input("Nama barang: ")
 harga = int(input("Harga satuan: "))
 jumlah = int(input("Jumlah beli: "))
 persen = float(input("Diskon (%): "))
 
+# Proses
 total = harga * jumlah
 diskon = total * persen / 100
 bayar = total - diskon
 
+# Output
 print(f"{nama} x{jumlah}")
```

Hasil:

```
c7e020c Tambah komentar Input, Proses, Output di konversi_waktu.py
8e370b9 Tambah komentar Input, Proses, Output di konversi_suhu.py
548711e Tambah komentar Input, Proses, Output di kalkulator.py
caee393 Tambah komentar Input, Proses, Output di bmi.py
9dde794 Tambah komentar Input, Proses, Output di kasir.py
```

**Yang dicek:** 5 commit baru, satu file per commit, setiap pesan menyebut nama file. Isi perbaikan boleh berbeda-beda.

---

## Tugas 3. Program baru dengan riwayat bertahap

```bash
mkdir P3
# Tahap 1: tulis bagian input di P3/persegi_panjang.py, simpan
git add P3
git commit -m "Tambah input panjang dan lebar"
# Tahap 2: tambah bagian proses, simpan
git add P3
git commit -m "Tambah perhitungan luas dan keliling"
# Tahap 3: tambah bagian output, simpan
git add P3
git commit -m "Tampilkan luas dan keliling"
git log --oneline -3
python P3/persegi_panjang.py
```

Isi akhir `P3/persegi_panjang.py`:

```python
# persegi_panjang.py

# Input
panjang = float(input("Panjang (cm): "))
lebar = float(input("Lebar (cm): "))

# Proses
luas = panjang * lebar
keliling = 2 * (panjang + lebar)

# Output
print(f"Luas     : {luas} cm2")
print(f"Keliling : {keliling} cm")
```

Hasil:

```
742a324 Tampilkan luas dan keliling
0369d8f Tambah perhitungan luas dan keliling
416756c Tambah input panjang dan lebar

Panjang (cm): 8
Lebar (cm): 5
Luas     : 40.0 cm2
Keliling : 26.0 cm
```

**Yang dicek:** 3 commit untuk satu file, setiap commit menambah satu bagian, dan program berjalan dengan hasil 40.0 dan 26.0.

---

## Tugas 4. Membaca diff dan membatalkan perubahan

```bash
# ubah baris diskon di P2/kasir.py menjadi: diskon = total * persen, lalu simpan
git diff
git restore P2/kasir.py
git status
```

Hasil:

```diff
--- a/P2/kasir.py
+++ b/P2/kasir.py
@@ -9,7 +9,7 @@ persen = float(input("Diskon (%): "))
 
 # Proses
 total = harga * jumlah
-diskon = total * persen / 100
+diskon = total * persen
 bayar = total - diskon
```

```
On branch main
nothing to commit, working tree clean
```

**Yang dicek:** tangkapan layar `git diff` yang menunjukkan baris `-` dan `+`, lalu status bersih. **Tidak ada commit baru** di tugas ini.

---

## Tugas 5. Catatan Git

```bash
# buat catatan_git.md di folder pemdas, isi jawaban, simpan
git add catatan_git.md
git commit -m "Tambah catatan Git pertemuan 3"
git log --oneline -1
```

Hasil:

```
728260a Tambah catatan Git pertemuan 3
```

Contoh jawaban (mahasiswa menulis dengan kalimat sendiri):

1. **git diff vs git diff --staged:** `git diff` menampilkan perubahan yang belum di-`git add`; `git diff --staged` menampilkan perubahan yang sudah di staging area.
2. **.gitignore:** daftar file atau folder yang diabaikan Git. Contoh: `__pycache__/` dan `.vscode/`.
3. **Alur kerja harian:** ubah file → `git status` → `git diff` → `git add` → `git commit -m`.
4. **git restore:** dipakai untuk membatalkan perubahan yang belum di-commit. Risikonya perubahan hilang permanen, jadi cek dulu dengan `git diff`.

Isi lengkap ada di `catatan_git.md` di dalam zip.

---

## Tantangan. Mengintip versi pertama

```bash
git log --oneline
# hash commit "Tambah 5 program tugas pertemuan 2" = 5e1ea03
git show 5e1ea03:P2/kasir.py
# salin hasilnya ke catatan_git.md di bagian "Versi pertama kasir.py", simpan
git add catatan_git.md
git commit -m "Tambah versi pertama kasir.py ke catatan Git"
```

Hasil `git show` (versi pertama, belum ada komentar):

```python
nama = input("Nama barang: ")
harga = int(input("Harga satuan: "))
jumlah = int(input("Jumlah beli: "))
persen = float(input("Diskon (%): "))

total = harga * jumlah
diskon = total * persen / 100
bayar = total - diskon

print(f"{nama} x{jumlah}")
print(f"Total  : Rp{total:,.0f}")
print(f"Diskon : Rp{diskon:,.0f}")
print(f"Bayar  : Rp{bayar:,.0f}")
```

Contoh kalimat perbedaan: *Versi pertama belum punya komentar judul dan komentar Input, Proses, Output.*

---

## Riwayat akhir repository

```
e04b1d9 Tambah versi pertama kasir.py ke catatan Git
728260a Tambah catatan Git pertemuan 3
742a324 Tampilkan luas dan keliling
0369d8f Tambah perhitungan luas dan keliling
416756c Tambah input panjang dan lebar
c7e020c Tambah komentar Input, Proses, Output di konversi_waktu.py
8e370b9 Tambah komentar Input, Proses, Output di konversi_suhu.py
548711e Tambah komentar Input, Proses, Output di kalkulator.py
caee393 Tambah komentar Input, Proses, Output di bmi.py
9dde794 Tambah komentar Input, Proses, Output di kasir.py
5e1ea03 Tambah 5 program tugas pertemuan 2
ad23a84 Tambah program pertemuan 1
22f86b4 Tambah .gitignore
```

**Ringkasan jumlah commit:** Tugas 1 = 3, Tugas 2 = 5, Tugas 3 = 3, Tugas 4 = 0, Tugas 5 = 1, Tantangan = 1. Total 12 commit wajib, 13 dengan tantangan.
