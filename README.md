# Kalkulator Indeks Massa Tubuh (IMT)

Aplikasi berbasis konsol (*Command Line Interface* / CLI) menggunakan bahasa **Python** untuk menghitung nilai **Indeks Massa Tubuh (IMT)** atau *Body Mass Index* (BMI), mengklasifikasikan status berat badan berdasarkan ambang batas WHO, memberikan saran kesehatan, serta menyimpan riwayat perhitungan selama sesi berjalan.

Proyek ini disusun sebagai Tugas Akhir mata kuliah **Dasar Pemrograman** — Program Studi D-3 Teknik Informatika, Fakultas Vokasi, Universitas Sumatera Utara (KOM A1'26).

---

## Fitur Utama
* **Perhitungan IMT Otomatis:** Menghitung nilai IMT dari berat badan (kg) dan tinggi badan (cm yang dikonversi ke meter) dengan pembulatan dua angka di belakang koma.
* **Klasifikasi Status & Saran Kesehatan:** Mengelompokkan hasil ke dalam kategori *Underweight*, *Normal*, *Overweight*, dan *Obesitas* beserta saran yang relevan.
* **Validasi Input:** Memastikan input nama berupa huruf serta berat dan tinggi badan berupa angka (mendukung tanda koma `,` maupun titik `.`).
* **Riwayat Perhitungan (*History*):** Menyimpan data perhitungan selama program berjalan dan menampilkannya kembali melalui menu riwayat.

---

## Cara Menjalankan Program

### Prasyarat
* **Python 3.x** terpasang di komputer/laptop.
* Terminal / *Command Prompt* / *PowerShell* atau IDE (seperti VS Code / IDLE).

### Langkah-Langkah Menjalankan
1. *Clone* atau unduh *repository* ini ke perangkat lokal:
   ```bash
   git clone <URL_REPOSITORY_KAMU>
   cd <NAMA_FOLDER_REPOSITORY>

2. Jalankan berkas utama program Python melalui terminal:
python main.py
(Sesuaikan main.py dengan nama berkas .py utama di repository kalian).
Pilih menu yang tersedia pada layar konsol:
1 — Hitung IMT (masukkan Nama, Berat Badan dalam kg, dan Tinggi Badan dalam cm).
2 — Lihat History Data (menampilkan daftar perhitungan yang sudah dilakukan).
3 — Keluar (menghentikan program).

Identitas Anggota Kelompok & Pembagian Kontribusi

Dosen Pengampu: Ade Maulana, S.Kom., M.T.I.
Asisten Laboratorium: Prawisdha Rizqya Anhar

	No. Nama	                NIM	        Pembagian Kontribusi
	1	Riddhi Suarika	        261712002	[Pembuatan makalah]
	2	Nikel Pebitkara Pardede 261712016	[Pengembangan kode, penyusunan readme, repository github]
	3	Viona Tiora             261712019	[Pengembangan code, dokumentasi]
	4	Jessica Nathania Gea	261712009	[Powerpoint]
	5	Jeri Fristiyani Zai     261712022	[Powerpoint]
