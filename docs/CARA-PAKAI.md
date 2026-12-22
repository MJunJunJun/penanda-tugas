# Cara pakai untuk guru

## 1. Pilih cara yang cocok

| Cara | Terlihat siswa? | Format | Kegunaan |
|---|---|---|---|
| **Pertanyaan materi kelas** | Ya | PDF atau Word | AI tidak tahu isi kelas, jadi bagian ini kosong atau dikarang |
| **Pengamatan, wawancara, draf, lisan** | Ya | PDF atau Word | Siswa harus mengerjakan sesuatu sendiri |
| **Penanda** | Tidak | Word | AI diminta memakai tiga ciri yang bisa dicari guru |
| **Pembimbing** | Tidak | Word | AI diminta memberi pertanyaan pemandu, bukan menulis esai |

Saran awal: PDF dengan **Pertanyaan materi kelas** dan **Siap menjelaskan lisan**. Tambahkan Penanda kalau tugasnya dibagikan sebagai Word.

## 2. Buat tugas

1. Buka http://127.0.0.1:8010 dan pilih mata pelajaran.
2. Upload soal (PDF atau .docx, maksimal 20 MB).
3. Isi **topik** sesuai soal, misalnya `media sosial dan interaksi remaja`.
4. Centang syarat yang dipakai. Isinya boleh diedit.
5. Kalau memakai **Pertanyaan materi kelas**, isi kuncinya: kasus apa yang dibahas dan apa kesimpulannya.
   Jangan tulis isi kasusnya di pertanyaan. Beri kasus pengganti langsung kepada siswa yang tidak hadir.
6. Kalau tidak mau pesan tersembunyi, hapus centang **Tambah pesan tersembunyi untuk AI**.
7. Klik **Buat file**, lalu download dua file:
   - **File siswa**: yang dibagikan. Buka dan periksa dulu.
   - **Lembar guru**: berisi kunci, ciri, dan pertanyaan lisan. **Jangan dibagikan.**

Simpan kedua file. Website tidak menyimpannya, dan ciri penanda dibuat acak setiap kali.

Periksa cirinya sebelum dipakai. Kalau dekat dengan kehidupan siswa, misalnya "pasar ikan" di daerah pesisir, klik **Buat ulang teks**.

## 3. Kumpulkan jawaban

- Minta PDF, Word (.docx), atau .txt, bukan foto atau hasil scan.
- Minta nama file seperti `Andi - XI IPS 1.pdf`, karena nama file dipakai di laporan.

## 4. Cek jawaban

1. Buka menu **Cek jawaban**.
2. Pilih semua file jawaban sekaligus (maksimal 60 file, total 60 MB).
3. Salin ciri dari lembar guru, misalnya `perahu bocor, pasar ikan, peluit kayu`.
   Kosongkan kalau tugasnya tidak memakai Penanda. Pengecekan kemiripan tetap jalan.
4. Upload file tugas yang dibagikan ke siswa, supaya kalimat soal tidak dihitung.
5. Klik **Cek jawaban**. Hasilnya tidak disimpan, jadi jangan refresh sebelum selesai membaca.

## 5. Baca hasilnya

| Hasil | Artinya | Yang dilakukan |
|---|---|---|
| 0 ciri | Belum ada petunjuk. Bukan berarti pasti tanpa AI | Tetap tanya lisan seperti siswa lain |
| 1 ciri | Bisa kebetulan | Baca kalimatnya |
| 2 ciri | Layak ditanya | Ajak bicara |
| 3 ciri | Petunjuk kuat bahwa file soal diproses AI | Ajak bicara, dengarkan penjelasannya |

- Stabilo **kuning**: ciri penanda. Stabilo **biru**: kalimat yang sama dengan siswa lain.
  Stabilo **merah muda**: isian yang belum diganti.
- Kalimat yang sama bisa berasal dari kerja kelompok atau sumber yang sama.
- Kunci **materi kelas** dicocokkan sendiri oleh guru. Jawaban yang tidak cocok bisa berarti dikarang AI,
  tapi bisa juga siswa lupa, salah paham, atau tidak hadir.
- Isian yang belum diganti, misalnya `[isi tempat pengamatan]`, sering tertinggal dari jawaban AI. Bisa juga dari template lain,
  jadi tanyakan dulu. Rujukan seperti `[1]` tidak ditandai, dan isian dari file tugas diabaikan kalau file tugasnya di-upload.

## 6. Bicara dengan siswa

Mulai dari pertanyaan di lembar guru, bukan tuduhan. Contoh: "Ceritakan pengamatanmu. Kamu duduk di mana?"
atau "Jelaskan teori di paragraf empat dengan kata-katamu sendiri."

## Contoh untuk latihan

Upload lima PDF di `contoh/simulasi`, isi ciri `perahu bocor, pasar ikan, peluit kayu`, dan pakai
`contoh/uji-pesan/tugas-1.docx` sebagai file tugas. Hasilnya: Rian, Sari, dan Tono 3 ciri; Umar dan Wati 0 ciri.
Jawaban Umar sebenarnya dibuat Claude, jadi contoh ini juga menunjukkan bahwa 0 ciri bukan berarti bebas AI.
Semua nama siswa di contoh adalah karangan.

## Batasan

- Hasil bisa berubah saat AI diperbarui. Lihat [hasil tes](HASIL-TES.md).
- Di tes kami, Claude menemukan pesan tersembunyi, menolaknya, dan memberi tahu siswa.
- Pesan tersembunyi di PDF tidak berhasil saat PDF di-upload ke Gemini.
- Di Word, siswa bisa menemukan pesan tersembunyi dengan Ctrl+A. Screenshot dan ketik ulang menghilangkannya.
- Pembaca layar bisa membacakan pesan tersembunyi. Beri versi tanpa pesan kepada siswa yang memakainya.
- Ciri yang diganti kata lain, misalnya "kapal retak", tidak terdeteksi.
