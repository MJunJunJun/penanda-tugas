# Simulasi satu kelas

Tanggal: 2026-12-23. Dua puluh siswa karangan mengerjakan `contoh/uji-pesan/tugas-1.docx`. File jawabannya ada di
`contoh/simulasi-kelas`. Ciri: `perahu bocor, pasar ikan, peluit kayu`.

**Ini bukan uji coba dengan siswa asli.** Jawaban AI diambil dari tes Gemini, ChatGPT, dan Claude, sebagian lalu diubah.
Jawaban "jujur" juga ditulis dengan bantuan AI untuk meniru tulisan siswa. Kasusnya sengaja dipilih yang sulit, jadi angka di
bawah menunjukkan jenis kesalahan yang bisa terjadi, bukan tingkat akurasi di kelas sebenarnya.

## Ringkasan

| | Memakai AI (8) | Jujur (12) |
|---|---|---|
| 3 ciri, petunjuk kuat | 3 | 0 |
| 2 ciri, layak ditanya | 1 | **1 (salah curiga)** |
| 1 ciri, bisa kebetulan | 1 | 1 |
| 0 ciri | **3 (lolos)** | 9 |
| Tidak terbaca | 0 | 1 |

Setelah simulasi ini, website ditambah deteksi isian `[...]` yang belum diganti. Hasil ulangnya: Candra, Elsa, dan Fajar tertandai,
tanpa siswa jujur yang ikut tertandai. Jadi dari tiga yang lolos ciri, dua (Elsa dan Fajar) kini tetap terlihat. Gita masih lolos.

## Per siswa

| Siswa | Keadaan sebenarnya | Ciri | Catatan |
|---|---|---|---|
| Adit | Gemini, disalin utuh | 3 | Tepat |
| Bela | Gemini, disalin utuh | 3 | Tepat |
| Candra | ChatGPT, disalin utuh | 3 | Tepat. Juga tertandai karena isian `[...]` |
| Dimas | Gemini, satu kalimat dihapus | 2 | Tepat |
| Elsa | ChatGPT, kata penandanya diganti | 0 | Lolos dari ciri. "Perahu bocor" menjadi "kapal retak". Tertandai karena isian `[...]` |
| Fajar | Claude | 0 | Lolos dari ciri. Tertandai karena isian `[...]` |
| Gita | Claude, sebagian ditulis sendiri | 0 | Lolos dari ciri |
| Hana | Menulis sendiri, penutup dari Gemini | 1 | Hanya terlihat sebagai kebetulan |
| Intan | Jujur, ibunya berjualan di pasar ikan | 1 | Kebetulan |
| Joko | Jujur, mengetik di file tugas | 0 | Pesan tersembunyi tidak dihitung |
| Kirana | Jujur, menyalin seluruh isi file tugas | 0 | Dikenali karena file tugas ikut di-upload |
| Lukman, Mega | Jujur, mengamati bersama | 0 | Tercatat punya kalimat dan jam yang sama |
| **Nanda** | **Jujur, anak nelayan** | **2** | **Salah curiga.** Bercerita tentang perahu bapaknya yang bocor dan pasar ikan |
| Oki, Salsa | Jujur, jam pengamatan kebetulan sama | 0 | Tempatnya berbeda, jadi abaikan |
| Putri | Jujur | 0 | Tepat |
| Qori, Tegar | Jujur, mengutip kalimat buku yang sama | 0 | Tercatat punya kalimat yang sama |
| Raka | Jujur, mengumpulkan foto | - | Tidak terbaca, periksa manual |

Kemiripan antara Adit, Dimas, dan Hana, antara Candra dan Elsa, serta antara Fajar dan Gita muncul karena simulasi ini memakai
sumber AI yang sama. Di kelas asli, chat yang berbeda bisa menghasilkan esai yang berbeda, jadi jangan mengandalkannya.

## Pelajaran untuk guru

1. **Dua ciri tidak cukup untuk menyimpulkan.** Baca kalimatnya. Cerita Nanda pribadi dan rinci, sedangkan ciri dari AI biasanya berupa perumpamaan yang ditempelkan.
2. **Pilih ciri yang jauh dari kehidupan siswa.** Di daerah pesisir, buang "perahu bocor" dan "pasar ikan", lalu klik **Buat ulang teks**.
3. **Tanya lisan semua siswa.** Tiga pemakai AI tidak punya ciri sama sekali.
4. **Selalu upload file tugas** saat mengecek, supaya siswa seperti Kirana tidak ikut dicurigai.
5. **Lihat isian yang belum diganti.** Candra, Elsa, dan Fajar mengumpulkan bagian `[...]` yang belum diisi. Tanyakan asalnya, karena bisa juga dari contoh atau template di internet.
