# 26M13 — Pemrograman Dasar & Git

Kumpulan jawaban tugas kelas **26M13** untuk mata kuliah **Pemrograman Dasar & Git**. Setiap folder berisi tugas satu pertemuan.

## Struktur Repository

```
26M13/
├── P1/   Pertemuan 1 — Pengenalan Python, print(), pseudocode & terminal
├── P2/   Pertemuan 2 — Variabel, input(), operator aritmatika & f-string
└── P3/   Pertemuan 3 — Git dasar (init, add, commit, diff, restore, show)
```

## Pertemuan 1 — Dasar Python & Terminal

| File | Keterangan |
|------|------------|
| [`biodata.py`](P1/biodata.py) | Tugas 1: menampilkan biodata, satu keterangan per baris |
| [`kartu_nama.py`](P1/kartu_nama.py) | Tugas 2: kartu mahasiswa dengan bingkai garis |
| [`pseudocode_luas_persegi_panjang.txt`](P1/pseudocode_luas_persegi_panjang.txt) | Tugas 3: pseudocode luas persegi panjang |
| [`luas_persegi_panjang.png`](P1/luas_persegi_panjang.png) | Tugas 3: flowchart luas persegi panjang |
| [`struk.py`](P1/struk.py) | Tugas 4: struk warung makan, semua hitungan oleh Python |
| [`perkenalan.py`](P1/perkenalan.py) | Tugas 5: perbaikan program yang error (SyntaxError & NameError) |
| [`perintah_terminal.txt`](P1/perintah_terminal.txt) | Tugas 6: latihan perintah terminal (`cd`, `mkdir`, `touch`, `pwd`, `ls`) |
| [`nama_ascii.py`](P1/nama_ascii.py) | Tantangan: menampilkan nama dalam huruf besar ASCII |

## Pertemuan 2 — Input, Proses, Output

| File | Keterangan |
|------|------------|
| [`kasir.py`](P2/kasir.py) | Tugas 1: kasir dengan diskon dalam persen |
| [`konversi_suhu.py`](P2/konversi_suhu.py) | Tugas 2: Celsius ke Fahrenheit, Reamur, dan Kelvin |
| [`kalkulator.py`](P2/kalkulator.py) | Tugas 3: hasil ketujuh operator aritmatika (`+ - * / // % **`) |
| [`bmi.py`](P2/bmi.py) | Tugas 4: menghitung Indeks Massa Tubuh (BMI) |
| [`konversi_waktu.py`](P2/konversi_waktu.py) | Tugas 5: jumlah detik menjadi jam, menit, dan detik |
| [`struk.py`](P2/struk.py) | Tantangan: struk untuk dua barang |

## Pertemuan 3 — Git Dasar

| File | Keterangan |
|------|------------|
| [`persegi_panjang.py`](P3/persegi_panjang.py) | Tugas 3: program luas & keliling yang dibuat lewat commit bertahap |
| [`readme.md`](P3/readme.md) | Langkah lengkap, perintah Git, dan hasil setiap tugas pertemuan 3 |

Materi yang dibahas: `git init`, `.gitignore`, `git add`, `git commit`, `git log`, `git status`, `git diff`, `git restore`, dan `git show`.

## Cara Menjalankan

Pastikan Python 3 sudah terpasang, lalu jalankan dari folder utama repository:

```bash
python P1/biodata.py
python P2/kasir.py
python P3/persegi_panjang.py
```

Program di P2 dan P3 meminta input dari keyboard, jadi ketik nilainya lalu tekan Enter.

Contoh:

```
$ python P3/persegi_panjang.py
Panjang (cm): 8
Lebar (cm): 5
Luas     : 40.0 cm2
Keliling : 26.0 cm
```

## Penulis

**Nirwan Yakub** — Kelas 26M13
