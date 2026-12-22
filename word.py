"""Menyisipkan penanda dan syarat ke file Word (.docx) tanpa mengubah isi aslinya."""
import io
import posixpath
import zipfile

from lxml import etree

from errors import PdfError

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument"
_MAX_UNZIPPED = 100 * 1024 * 1024
_BUKAN_WORD = "File ini bukan Word .docx yang bisa dibaca."


def _parse(data: bytes):
    parser = etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False)
    return etree.fromstring(data, parser)


def _el(parent, tag, **attrs):
    return etree.SubElement(parent, W + tag, {W + k: v for k, v in attrs.items()})


def _paragraf(text, *, bold=False, size=None, page_break=False, hidden=False):
    p = etree.Element(W + "p")
    ppr = _el(p, "pPr")
    if page_break:
        _el(ppr, "pageBreakBefore")
    if hidden:
        _el(ppr, "spacing", before="0", after="0", line="20", lineRule="exact")
    else:
        _el(ppr, "spacing", before="0", after="160")
    r = _el(p, "r")
    rpr = _el(r, "rPr")
    if bold:
        _el(rpr, "b")
    if hidden:
        _el(rpr, "noProof")  # tanpa garis merah pemeriksa ejaan
        _el(rpr, "color", val="FFFFFF")
        size = 1
    if size:
        _el(rpr, "sz", val=str(size * 2))
        _el(rpr, "szCs", val=str(size * 2))
    t = _el(r, "t")
    t.text = text
    return p


def _buka(data: bytes):
    """Kembalikan (zip, nama bagian dokumen, root, body)."""
    try:
        z = zipfile.ZipFile(io.BytesIO(data))
        if sum(i.file_size for i in z.infolist()) > _MAX_UNZIPPED:
            raise PdfError("Isi file Word terlalu besar.")
        if any(i.filename.lower().endswith("vbaproject.bin") for i in z.infolist()):
            raise PdfError("File Word berisi makro. Simpan ulang sebagai .docx biasa.")
        rels = _parse(z.read("_rels/.rels"))
        target = next(r.get("Target") for r in rels if r.get("Type") == _REL)
        name = posixpath.normpath(target.lstrip("/"))
        root = _parse(z.read(name))
    except PdfError:
        raise
    except Exception:
        raise PdfError(_BUKAN_WORD) from None
    body = root.find(W + "body")
    if body is None:
        raise PdfError(_BUKAN_WORD)
    return z, name, root, body


def _tersembunyi(t) -> bool:
    rpr = t.getparent().find(W + "rPr")
    if rpr is None:
        return False
    nilai = lambda tag: (rpr.find(W + tag).get(W + "val") or "") if rpr.find(W + tag) is not None else None
    ukuran = nilai("sz")
    return (nilai("color") or "").upper() == "FFFFFF" or bool(ukuran and ukuran.isdigit() and int(ukuran) < 6) \
        or nilai("vanish") == ""


def baca(data: bytes, semua: bool = True) -> str:
    """Teks dokumen, satu baris per paragraf. semua=False melewati teks tersembunyi."""
    body = _buka(data)[3]
    return "\n".join("".join(t.text or "" for t in p.iter(W + "t") if semua or not _tersembunyi(t))
                     for p in body.iter(W + "p"))


def sisipkan(data: bytes, text: str | None, syarat: list[str]) -> bytes:
    z, name, root, body = _buka(data)
    baru = []
    if text is not None:
        baru.append(_paragraf(text, hidden=True))
    if syarat:
        baru.append(_paragraf("Syarat Pengerjaan", bold=True, size=16, page_break=True))
        baru.append(_paragraf("Esaimu harus memenuhi syarat berikut:"))
        baru += [_paragraf(f"{n}. {s}") for n, s in enumerate(syarat, 1)]
    # sectPr (ukuran halaman) harus tetap jadi elemen terakhir di body.
    at = len(body)
    if at and body[-1].tag == W + "sectPr":
        at -= 1
    body[at:at] = baru

    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as hasil:
        for item in z.infolist():
            isi = z.read(item)
            if item.filename == name:
                isi = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
            hasil.writestr(item, isi)
    return out.getvalue()
