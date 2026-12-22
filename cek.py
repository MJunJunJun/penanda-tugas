"""Memeriksa jawaban siswa: ciri penanda, potongan kalimat yang sama, dan jam kejadian yang sama."""
import re
import unicodedata
from itertools import combinations

import pymupdf

import word
from errors import PdfError

MAX_FILES = 60
MAX_CHARS = 200_000
MAX_PAGES = 100
JENDELA = 25  # kata-kata satu ciri boleh terpisah sejauh ini
N = 5  # panjang minimal potongan yang dianggap sama
MIN_KATA_SAMA = 15
_KATA = re.compile(r"\w+")
# Isian yang lupa diganti, misalnya "[isi nama tempat]". Rujukan seperti "[1]" atau "[Soekanto, 2010]" tidak termasuk.
_KURUNG = re.compile(r"\[([^\[\]]{3,500})\]")
_ISIAN = re.compile(r"\b(isi|isikan|tulis|tuliskan|sebutkan|ceritakan|jelaskan|masukkan|tambahkan|lengkapi|sesuaikan|nama|kelas|"
                    r"hari|tanggal|waktu|jam|pukul|tempat|lokasi|misalnya|satu kalimat|insert|your)\b", re.I)
_JAM = re.compile(r"(?<![\d.,:])([01]?\d|2[0-3])[.:]([0-5]\d)(?![\d]|[.,:]\d)")


def baca(nama: str, data: bytes, semua: bool = False) -> str:
    """Teks yang terlihat di file. semua=True ikut membaca teks tersembunyi."""
    if data.startswith(b"PK"):
        teks = word.baca(data, semua)
    elif nama.lower().endswith(".txt"):
        teks = data.decode("utf-8-sig", errors="replace")
    else:
        try:
            with pymupdf.open(stream=data, filetype="pdf") as doc:
                if doc.needs_pass:
                    raise PdfError("PDF terkunci password.")
                if doc.page_count > MAX_PAGES:
                    raise PdfError(f"PDF lebih dari {MAX_PAGES} halaman.")
                teks = "\n".join(
                    "".join(s["text"] for s in baris["spans"] if semua or s["size"] >= 3)
                    for page in doc for blok in page.get_text("dict")["blocks"] for baris in blok.get("lines", []))
        except PdfError:
            raise
        except Exception:
            raise PdfError("Bukan PDF, Word .docx, atau .txt yang bisa dibaca.") from None
    teks = unicodedata.normalize("NFKC", teks)
    if not teks.strip():
        raise PdfError("Tidak ada teks yang bisa dibaca. Mungkin hasil scan atau foto.")
    return teks[:MAX_CHARS]


def _potongan(kata: list) -> set:
    return {tuple(kata[i:i + N]) for i in range(len(kata) - N + 1) if None not in kata[i:i + N]}


class _Jawaban:
    def __init__(self, nama: str, teks: str, soal: set):
        self.nama, self.teks = nama, teks
        self.posisi = [m.span() for m in _KATA.finditer(teks)]
        self.kata = [teks[a:b].lower() for a, b in self.posisi]
        # Kalimat dari soal, termasuk pesan tersembunyinya, tidak ikut diperiksa.
        buang = {k for i in range(len(self.kata) - N + 1) if tuple(self.kata[i:i + N]) in soal
                 for k in range(i, i + N)}
        self.kata = [None if i in buang else k for i, k in enumerate(self.kata)]
        self.potongan = _potongan(self.kata)
        self.tanda = [""] * len(self.kata)  # jenis stabilo per kata

    def tandai(self, i: int, j: int, jenis: str) -> None:
        for k in range(i, j + 1):
            if self.kata[k] is not None and self.tanda[k] not in ("ciri", "kosong"):
                self.tanda[k] = jenis

    def bagian(self) -> list[dict]:
        """Seluruh teks, dipecah menurut jenis stabilonya."""
        hasil, akhir, i = [], 0, 0
        while i < len(self.tanda):
            jenis, k = self.tanda[i], i
            while k + 1 < len(self.tanda) and self.tanda[k + 1] == jenis:
                k += 1
            if jenis:
                a, b = self.posisi[i][0], self.posisi[k][1]
                if a > akhir:
                    hasil.append({"teks": self.teks[akhir:a], "jenis": ""})
                hasil.append({"teks": self.teks[a:b], "jenis": jenis})
                akhir = b
            i = k + 1
        if akhir < len(self.teks):
            hasil.append({"teks": self.teks[akhir:], "jenis": ""})
        return hasil

    def kutip(self, i: int, j: int, konteks: int = 6) -> str:
        a, b = max(0, i - konteks), min(len(self.posisi) - 1, j + konteks)
        isi = " ".join(self.teks[self.posisi[a][0]:self.posisi[b][1]].split())
        return ("…" if a else "") + isi + ("…" if b < len(self.posisi) - 1 else "")


def _cocok(kata, target: str) -> bool:
    # Terima akhiran pendek seperti "perahunya".
    return kata is not None and (kata == target or
                                 len(target) >= 4 and kata.startswith(target) and len(kata) - len(target) <= 3)


def _cari_ciri(j: _Jawaban, ciri: str) -> dict:
    target = [m.group().lower() for m in _KATA.finditer(ciri)]
    n = len(target)
    utuh = [i for i in range(len(j.kata) - n + 1) if all(_cocok(j.kata[i + k], t) for k, t in enumerate(target))]
    for i in utuh:
        j.tandai(i, i + n - 1, "ciri")
    if utuh:
        return {"ciri": ciri, "ada": True, "terpisah": False, "kutipan": j.kutip(utuh[0], utuh[0] + n - 1)}
    terakhir = {}
    terbaik = None
    for i, k in enumerate(j.kata):
        for t in target:
            if _cocok(k, t):
                terakhir[t] = i
        if len(terakhir) == len(set(target)):
            awal, akhir = min(terakhir.values()), max(terakhir.values())
            if akhir - awal < JENDELA and (terbaik is None or akhir - awal < terbaik[1] - terbaik[0]):
                terbaik = (awal, akhir)
    if terbaik:
        j.tandai(*terbaik, "ciri")
        return {"ciri": ciri, "ada": True, "terpisah": True, "kutipan": j.kutip(*terbaik)}
    return {"ciri": ciri, "ada": False, "terpisah": False, "kutipan": ""}


def _isian_kosong(j: _Jawaban) -> list[str]:
    hasil = []
    for m in _KURUNG.finditer(j.teks):
        kata = [i for i, (a, b) in enumerate(j.posisi) if a >= m.start() and b <= m.end()]
        # Kurung siku yang berasal dari soal bukan isian siswa.
        if _ISIAN.search(m[1]) and any(j.kata[i] is not None for i in kata):
            j.tandai(kata[0], kata[-1], "kosong")
            hasil.append(" ".join(m[0].split()))
    return hasil


def _rentang(j: _Jawaban, sama: set) -> list[tuple[int, int]]:
    tanda = [False] * len(j.kata)
    for i in range(len(j.kata) - N + 1):
        if tuple(j.kata[i:i + N]) in sama:
            tanda[i:i + N] = [True] * N
    rentang, mulai = [], None
    for i, t in enumerate(tanda + [False]):
        if t and mulai is None:
            mulai = i
        elif not t and mulai is not None:
            rentang.append((mulai, i - 1))
            mulai = None
    return rentang


def _kesamaan(a: _Jawaban, b: _Jawaban) -> dict | None:
    sama = a.potongan & b.potongan
    if not sama:
        return None
    rentang = _rentang(a, sama)
    jumlah = sum(k - i + 1 for i, k in rentang)
    if jumlah < MIN_KATA_SAMA:
        return None
    for j, daftar in ((a, rentang), (b, _rentang(b, sama))):
        for r in daftar:
            j.tandai(*r, "mirip")
    rentang.sort(key=lambda r: r[0] - r[1])
    return {"a": a.nama, "b": b.nama, "kata": jumlah,
            "kutipan": [a.kutip(i, k, 0) for i, k in rentang[:5]]}


def _jam_sama(jawaban: list[_Jawaban]) -> list[dict]:
    jam = {}
    for j in jawaban:
        for m in _JAM.finditer(j.teks):
            i = next((n for n, (a, b) in enumerate(j.posisi) if b > m.start()), None)
            if i is None or j.kata[i] is None:
                continue
            kunci = f"{int(m[1]):02d}.{m[2]}"
            jam.setdefault(kunci, {}).setdefault(j.nama, j.kutip(i, i + 1, 8))
    return [{"jam": k, "siswa": [{"nama": n, "kutipan": q} for n, q in v.items()]}
            for k, v in sorted(jam.items(), key=lambda x: (-len(x[1]), x[0])) if len(v) > 1]


def periksa(files: list[tuple[str, bytes]], ciri: list[str], soal: tuple[str, bytes] | None) -> dict:
    ciri = list(dict.fromkeys(c for c in (" ".join(c.split()) for c in ciri) if _KATA.search(c)))
    if len(ciri) > 10 or any(len(c) > 100 for c in ciri):
        raise PdfError("Maksimal 10 ciri, masing-masing 100 karakter.")
    if not 1 <= len(files) <= MAX_FILES:
        raise PdfError(f"Upload 1 sampai {MAX_FILES} jawaban.")
    if not ciri and len(files) < 2:
        raise PdfError("Isi ciri yang dicari, atau upload minimal dua jawaban untuk dibandingkan.")
    potongan_soal = set()
    if soal:
        try:
            potongan_soal = _potongan([m.group().lower() for m in _KATA.finditer(baca(*soal, semua=True))])
        except PdfError as e:
            raise PdfError(f"File soal: {e}") from None
    jawaban, gagal, dipakai = [], [], set()
    for nama, data in files:
        asli, n = nama, 2
        while nama in dipakai:
            nama, n = f"{asli} ({n})", n + 1
        dipakai.add(nama)
        try:
            jawaban.append(_Jawaban(nama, baca(asli, data), potongan_soal))
        except PdfError as e:
            gagal.append({"nama": nama, "alasan": str(e)})
    siswa = [{"nama": j.nama, "ciri": [_cari_ciri(j, c) for c in ciri], "kosong": _isian_kosong(j)} for j in jawaban]
    for s in siswa:
        s["jumlah"] = sum(c["ada"] for c in s["ciri"])
    mirip = [k for a, b in combinations(jawaban, 2) if (k := _kesamaan(a, b))]
    for s, j in zip(siswa, jawaban):  # setelah semua stabilo dipasang
        s["bagian"] = j.bagian()
    siswa.sort(key=lambda s: (-s["jumlah"], s["nama"].lower()))
    mirip.sort(key=lambda k: -k["kata"])
    return {"siswa": siswa, "mirip": mirip[:100], "jam": _jam_sama(jawaban), "gagal": gagal}
