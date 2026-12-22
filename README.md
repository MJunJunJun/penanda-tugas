# Penanda Tugas

Website untuk guru yang memberi tugas esai. Tujuannya membantu guru melihat siswa mana yang perlu diajak bicara
soal ketergantungan pada AI, bukan menghukum otomatis.

- **Buat tugas**: upload soal PDF atau Word, pilih syarat pengerjaan, lalu download file siswa dan lembar guru.
- **Cek jawaban**: upload banyak jawaban sekaligus, lalu lihat ringkasan per siswa dan bagian yang distabilo.

> Hasilnya petunjuk, bukan bukti. Jangan memberi hukuman atau nilai hanya dari hasil website ini.

## Dokumentasi

| Panduan | Isi |
|---|---|
| [Cara pakai](docs/CARA-PAKAI.md) | Langkah untuk guru, dari membuat tugas sampai membaca hasil |
| [Implementasi](docs/IMPLEMENTASI.md) | Uji coba di kelas, aturan pakai, privasi, dan syarat sebelum dipasang online |
| [Hasil tes ke AI](docs/HASIL-TES.md) | Catatan tes ke Gemini, ChatGPT, dan Claude, termasuk yang gagal |

## Pasang di laptop

Perlu [Python](https://www.python.org/downloads/) dan Git. Sudah dites di Windows 11 dengan Python 3.15.
Jalankan di PowerShell:

```powershell
git clone https://github.com/MJunJunJun/penanda-tugas.git
cd penanda-tugas
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m uvicorn app:app --port 8010
```

Buka http://127.0.0.1:8010. Tutup dengan Ctrl+C. Untuk menjalankan lagi, cukup perintah terakhir dari folder project.

## Untuk pengembang

| File | Isi |
|---|---|
| `app.py` | Alamat halaman dan API |
| `penanda.py`, `word.py` | Memproses PDF dan Word, membuat lembar guru |
| `cek.py` | Memeriksa jawaban siswa |
| `mapel.py` | Mata pelajaran dan daftar ciri |
| `syarat.py` | Syarat pengerjaan, cara cek, dan pertanyaan lisan |
| `static/` | Tampilan website |

Tes: `.venv\Scripts\python -m pip install -r requirements-dev.txt`, lalu `.venv\Scripts\python -m pytest -q`.

Menambah mapel: satu entri di `mapel.py` dan satu di `_KHUSUS` (`syarat.py`), lalu nyalakan ulang server.
Isi `text` di `syarat.py` dibaca siswa, jadi jangan menyebut penanda di situ.

## Lisensi

Lisensi untuk repo ini belum ditentukan. Project ini memakai PyMuPDF, yang berlisensi AGPL atau komersial.
Baca syaratnya sebelum menyebarkan atau memasang versi online.
