"""Syarat pengerjaan yang terlihat siswa, beserta cara ceknya untuk guru.

"text" dicetak di PDF siswa, jadi jangan menyebut penanda, AI, atau deteksi di situ.
"cek", "tanya", dan kunci dari guru hanya masuk ke lembar guru. Isian yang tersedia: {topik}.
"""

UMUM = {
    "wawancara": {
        "label": "Wawancara orang sekitar",
        "text": "Wawancarai satu orang di sekitarmu tentang {topik}. Minta izinnya, lalu tulis minimal dua kutipan, "
                "hubungan orang itu denganmu, serta waktu dan tempat wawancaranya. Nama lengkap tidak perlu ditulis.",
        "cek": "Kutipannya terdengar seperti omongan sehari-hari, dan waktu serta tempatnya masuk akal.",
        "tanya": ["Kenapa kamu memilih orang itu?", "Apa lagi yang dia ceritakan tapi tidak kamu tulis?"],
    },
    "kelas": {
        "label": "Pertanyaan materi kelas",
        "text": "Ceritakan kembali contoh kasus tentang {topik} yang kita bahas di kelas beserta kesimpulannya, "
                "lalu jelaskan apakah kamu setuju.",
        "cek": "Kasus dan kesimpulannya cocok dengan kunci. Kasus yang sama sekali lain bisa berarti karangan AI, "
               "tapi bisa juga siswa lupa, salah paham, atau tidak hadir. "
               "Beri kasus pengganti langsung kepada siswa yang tidak hadir.",
        "tanya": ["Bagaimana kasus itu dibahas di kelas?", "Bagian mana yang tidak kamu setujui?"],
        "butuh_kunci": True,
    },
    "draf": {
        "label": "Lampirkan draf dan revisi",
        "text": "Lampirkan kerangka atau draf awal esaimu, boleh berupa foto tulisan tangan. Tulis juga dua hal "
                "yang kamu ubah dari draf itu beserta alasannya.",
        "cek": "Draf dan hasil akhirnya berbeda, dan alasan perubahannya sesuai dengan isi esai.",
        "tanya": ["Bagian mana yang paling sulit ditulis?", "Kenapa kamu mengubah bagian ini?"],
    },
    "lisan": {
        "label": "Siap menjelaskan lisan",
        "text": "Bersiaplah menjelaskan isi esaimu secara lisan selama dua sampai tiga menit setelah tugas dikumpulkan.",
        "cek": "Siswa bisa menjelaskan gagasan utama dengan kata-katanya sendiri tanpa membaca.",
        "tanya": ["Apa gagasan utama esaimu dalam satu kalimat?", "Apa arti istilah ini menurut kamu?",
                  "Dari mana kamu mendapat contoh ini?"],
    },
}

# Satu syarat khas untuk tiap mapel: (label, text, cek, tanya)
_KHUSUS = {
    "umum": ("Pengamatan langsung",
             "Sertakan satu hasil pengamatanmu sendiri tentang {topik}. Tulis kapan, di mana, dan apa yang kamu lihat.",
             "Pengamatannya spesifik dan bisa dibayangkan, bukan gambaran umum.",
             ["Apa yang paling menarik dari pengamatanmu?", "Apa yang terjadi sebelum dan sesudahnya?"]),
    "sosiologi": ("Pengamatan sosial",
                  "Amati interaksi orang di satu tempat di sekitarmu selama sekitar 10 menit, lalu hubungkan hasilnya "
                  "dengan {topik}. Tulis waktu, tempat, dan apa yang kamu lihat tanpa menyebut nama orang.",
                  "Ada detail tempat dan perilaku yang khas, bukan pernyataan umum tentang masyarakat.",
                  ["Kenapa memilih tempat itu?", "Perilaku apa yang tidak kamu duga?"]),
    "sejarah": ("Jejak sejarah setempat",
                "Hubungkan {topik} dengan satu tempat, benda, atau cerita dari daerahmu sendiri. "
                "Jelaskan dari siapa atau dari mana kamu mengetahuinya.",
                "Tempat atau ceritanya memang ada di daerah itu dan sumbernya jelas.",
                ["Kapan terakhir kamu ke tempat itu?", "Siapa yang pertama kali menceritakannya padamu?"]),
    "bindo": ("Kutipan bacaan dengan halaman",
              "Pakai minimal dua kutipan dari buku yang kamu baca sendiri untuk membahas {topik}. "
              "Tulis judul, pengarang, dan nomor halamannya.",
              "Kutipan dan nomor halamannya cocok dengan buku aslinya.",
              ["Apa yang terjadi sebelum bagian yang kamu kutip?", "Kenapa memilih kutipan ini?"]),
    "ekonomi": ("Data harga setempat",
                "Catat harga dua barang atau jasa di warung, pasar, atau toko dekat rumahmu, lalu pakai data itu "
                "untuk membahas {topik}. Tulis tanggal dan tempatnya.",
                "Harganya wajar untuk daerah itu dan dipakai dalam pembahasan.",
                ["Di mana kamu mencatat harga ini?", "Apa kata penjualnya soal harga itu?"]),
    "geografi": ("Sketsa lokasi setempat",
                 "Buat sketsa sederhana satu lokasi di sekitarmu yang berkaitan dengan {topik}, "
                 "lalu jelaskan kondisinya di esai. Lampirkan sketsanya.",
                 "Sketsanya cocok dengan lokasi sebenarnya dan dengan penjelasan di esai.",
                 ["Bagian mana dari lokasi ini yang paling berubah?", "Dari arah mana kamu menggambarnya?"]),
    "ppkn": ("Kasus di lingkungan sendiri",
             "Ceritakan satu kejadian di sekolah atau lingkunganmu yang berkaitan dengan {topik}, "
             "tanpa menyebut nama orang. Jelaskan sikapmu dalam kejadian itu.",
             "Kejadiannya spesifik dan sikap siswa dijelaskan dengan alasan.",
             ["Apa yang akan kamu lakukan kalau kejadian itu terulang?", "Bagaimana pendapat pihak lain?"]),
    "ipa": ("Pengamatan dengan data",
            "Lakukan satu pengamatan sederhana yang aman terkait {topik}. "
            "Tulis alat yang dipakai, waktu, dan data hasilnya, lalu bahas di esaimu.",
            "Datanya masuk akal, termasuk kalau hasilnya tidak rapi atau tidak sesuai dugaan.",
            ["Apa yang tidak berjalan sesuai rencana?", "Bagaimana cara kamu mencatat data ini?"]),
    "senibudaya": ("Karya yang dilihat langsung",
                   "Bahas {topik} memakai satu karya seni atau pertunjukan yang pernah kamu lihat langsung. "
                   "Tulis kapan dan di mana kamu melihatnya, serta kesanmu.",
                   "Karyanya memang ada, dan kesannya memuat detail pribadi.",
                   ["Detail apa yang paling kamu ingat?", "Apa yang akan kamu ubah dari karya itu?"]),
}


def daftar(mapel: str) -> dict:
    """Semua syarat untuk satu mapel, dengan syarat khas mapel di urutan pertama."""
    khusus = dict(zip(("label", "text", "cek", "tanya"), _KHUSUS[mapel]))
    return {"khusus": khusus, **UMUM}
