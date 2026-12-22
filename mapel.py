"""Mata pelajaran dan ciri khas untuk penanda.

Penanda meminta tiga ciri sekaligus: satu perumpamaan, satu contoh sesuai mapel, dan satu benda.
Pilih yang nyata dan wajar (AI curiga pada fakta palsu), tapi jarang ditulis siswa secara kebetulan.
"""

PERUMPAMAAN = ["jembatan gantung", "layang-layang putus", "mercusuar tua", "jam pasir", "perahu bocor",
               "kincir angin", "benang kusut", "tangga bambu"]
BENDA = ["payung kuning", "sepeda ontel", "lonceng kuningan", "kursi rotan", "lampu petromaks",
         "peluit kayu", "koper kulit", "topi pandan"]

MAPEL = {
    "umum": {"label": "Umum", "contoh": ["pasar ikan", "bengkel sepeda", "tukang jahit keliling", "penjual es lilin"]},
    "sosiologi": {"label": "Sosiologi", "contoh": ["pasar ikan", "pangkalan becak", "arisan ibu-ibu nelayan", "pos ronda"]},
    "sejarah": {"label": "Sejarah", "contoh": ["stasiun kereta uap", "gudang garam", "kantor telegraf", "pabrik gula tua"]},
    "bindo": {"label": "Bahasa Indonesia", "contoh": ["surat penjaga mercusuar", "dongeng tukang perahu",
                                                       "buku harian penjahit", "pantun penjual jamu"]},
    "ekonomi": {"label": "Ekonomi", "contoh": ["penjual es lilin", "perajin gerabah", "peternak lebah", "tukang patri"]},
    "geografi": {"label": "Geografi", "contoh": ["tambak garam", "kebun salak", "dermaga penyeberangan", "ladang tembakau"]},
    "ppkn": {"label": "PPKn", "contoh": ["rapat warga soal sumur umum", "jadwal pos ronda", "iuran jembatan desa",
                                         "pemilihan ketua kelompok tani"]},
    "ipa": {"label": "IPA", "contoh": ["pembuat tahu", "perajin gerabah", "peternak lebah", "tambak garam"]},
    "senibudaya": {"label": "Seni Budaya", "contoh": ["pembuat topeng kayu", "perajin gerabah", "penabuh lesung",
                                                       "pelukis bak truk"]},
}
