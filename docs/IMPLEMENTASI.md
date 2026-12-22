# Panduan implementasi

Saat ini website cocok dipakai satu guru di laptopnya sendiri. Belum pernah dicoba dengan jawaban siswa asli,
jadi mulai dari kecil. Baca juga [simulasi satu kelas](SIMULASI-KELAS.md) untuk melihat kesalahan yang bisa terjadi.

## Tahap 1: uji coba satu guru, satu kelas

1. Pasang di laptop guru sesuai [README](../README.md) dan coba file di `contoh/simulasi`.
2. Pilih satu tugas esai. Pakai **Pertanyaan materi kelas** dan **Siap menjelaskan lisan**.
3. Sebelum tugas dibagikan, sampaikan aturan AI di kelas: apa yang boleh, apa yang tidak, dan bahwa jawaban akan diperiksa serta ditanya lisan.
4. Tanya lisan **semua** siswa atau pilih secara acak, supaya hasil website bisa dibandingkan dengan kenyataan.
5. Jangan pakai hasil website untuk nilai selama uji coba.

Catat angka ini:

| Yang dicatat | Kenapa penting |
|---|---|
| Siswa dengan 3 ciri yang mengaku memakai AI | Petunjuknya tepat |
| Siswa dengan 2 atau 3 ciri yang ternyata mengerjakan sendiri | **Salah tuduh**, paling penting diperhatikan |
| Siswa 0 ciri yang ternyata memakai AI | Yang lolos |
| Waktu guru untuk memeriksa | Apakah benar-benar membantu |

Lanjut hanya kalau tidak ada siswa jujur yang dirugikan dan guru merasa terbantu.

## Tahap 2: beberapa guru

- Tiap guru memasang di laptopnya sendiri. Dengan begitu, jawaban siswa tidak perlu dikirim ke server lain.
- Sepakati aturan yang sama di sekolah (contoh di bawah).
- Ganti kasus kelas dan buat ulang penanda untuk tiap kelas, karena siswa saling bercerita.
- Kumpulkan masukan sebelum memutuskan versi online.

Jangan menjalankan server dengan `--host 0.0.0.0` di jaringan sekolah. Belum ada login, jadi siapa pun di jaringan itu bisa membukanya.

## Contoh aturan sekolah

1. Hasil website hanya dipakai sebagai alasan untuk bertanya, bukan bukti pelanggaran.
2. Siswa selalu diberi kesempatan menjelaskan, dan boleh didampingi wali kelas.
3. Tindak lanjut pertama adalah pendampingan: bahas cara memakai AI yang sehat, lalu beri kesempatan menulis ulang.
4. Lembar guru dan hasil cek tidak dibagikan ke siswa lain.
5. Siswa yang memakai pembaca layar mendapat file tanpa pesan tersembunyi.

## Privasi

- Jawaban siswa memuat nama dan bisa memuat cerita pribadi. Perlakukan sebagai data pribadi anak.
- Website memproses file sementara dan tidak menyimpannya. Website juga tidak mengirim jawaban ke layanan AI.
- Jangan upload jawaban siswa asli ke repo GitHub ini.
- Sebelum versi online dipakai, bahas izin siswa dan orang tua serta aturan data pribadi dengan pihak sekolah.

## Tahap 3: versi online

Bagian ini **belum dibuat**. Semua syarat berikut perlu selesai sebelum alamatnya dibagikan:

- [ ] Login untuk guru
- [ ] HTTPS
- [ ] Batas jumlah request dan ukuran upload di server, bukan hanya di aplikasi
- [ ] Proses pengolahan file dipisah dan diberi batas waktu serta memori, karena file upload bisa rusak atau berbahaya
- [ ] Log tidak memuat isi jawaban atau nama siswa
- [ ] Tes dengan beberapa guru sekaligus. Saat ini file diproses satu per satu, jadi pengguna lain akan antre
- [ ] Tautan kode sumber di bawah halaman mengarah ke versi yang benar-benar dipasang (syarat AGPL)
- [ ] Ada orang yang bertanggung jawab memperbarui server dan menerima laporan masalah

## Perawatan

- Tes ulang ke Gemini, ChatGPT, dan Claude secara berkala, misalnya tiap awal semester, lalu catat di [HASIL-TES.md](HASIL-TES.md).
- Repo ini publik, jadi siswa bisa membaca cara kerjanya. Karena itu, andalkan pertanyaan materi kelas dan tanya lisan, yang tetap berguna walaupun siswa tahu.
