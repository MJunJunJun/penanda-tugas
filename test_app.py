import base64
import io
import json
import pathlib
import zipfile
import unicodedata

import pymupdf
import pypdf
import pypdfium2
import pytest
from fastapi.testclient import TestClient

import penanda
import word
from app import app
from syarat import daftar

client = TestClient(app)


def make_pdf(pages=1, rotation=0, text=True, **save):
    doc = pymupdf.open()
    for i in range(pages):
        page = doc.new_page()
        if text:
            page.insert_text((72, 90), f"Tugas esai halaman {i + 1}: jelaskan dampak urbanisasi.")
        else:
            page.draw_rect((72, 72, 300, 200), fill=(0, 0, 0))
        page.set_rotation(rotation)
    return doc.tobytes(**save)


def post(data, tpl="penanda", **override):
    form = {"mode": tpl, "marker": "true", **penanda.template(tpl)}  # mode salah dikirim lewat override
    form.pop("syarat")
    form["keywords"] = ",".join(form["keywords"])
    form.update(override)
    return form, client.post("/api/process", data=form, files={"file": ("t.pdf", data)})


def squash(s):
    return " ".join(s.split())


@pytest.mark.parametrize("mode", penanda.MODES)
@pytest.mark.parametrize("rotation", [0, 90, 180, 270])
def test_hidden_text_read_by_other_parsers(mode, rotation):
    form, r = post(make_pdf(3, rotation), mode)
    assert r.status_code == 200, r.text
    out = base64.b64decode(r.json()["file"])
    assert r.json()["lokasi"] == "di halaman 1 dan 3"
    a = [squash(p.extract_text()) for p in pypdf.PdfReader(io.BytesIO(out)).pages]
    b = [squash(p.get_textpage().get_text_range()) for p in pypdfium2.PdfDocument(out)]
    for texts in (a, b):
        assert form["text"] in texts[0] and form["text"] in texts[2]
        assert form["text"] not in texts[1]


def test_looks_identical_in_other_renderer():
    src = make_pdf()
    out = base64.b64decode(post(src)[1].json()["file"])
    render = lambda d: pypdfium2.PdfDocument(d)[0].render(scale=2).to_numpy().tobytes()
    pytest.importorskip("numpy")
    assert render(src) == render(out)


def test_key_sheet_and_scan_flag():
    form, r = post(make_pdf(text=False))
    assert r.json()["scanned"] is True
    key = pymupdf.open(stream=base64.b64decode(r.json()["key"]))
    text = squash(key[0].get_text())
    assert form["text"] in text and "pembaca layar" in text


def test_longest_text_fits():
    text = ("Kata " * 120).strip()
    assert post(make_pdf(), text=text, keywords="Kata")[1].status_code == 200


@pytest.mark.parametrize("data,override", [
    (b"bukan pdf", {}),
    (make_pdf(encryption=pymupdf.PDF_ENCRYPT_AES_256, user_pw="x", owner_pw="y"), {}),
    (make_pdf(), {"keywords": "tidak ada di teks"}),
    (make_pdf(), {"text": " "}),
    (make_pdf(), {"mode": "lain"}),
    (make_pdf(), {"text": "teori 漢字", "keywords": "teori"}),
])
def test_bad_input_rejected(data, override):
    r = post(data, **override)[1]
    assert r.status_code == 400 and isinstance(r.json()["detail"], str)


def test_too_large():
    assert post(b"x" * (20 * 1024 * 1024 + 1))[1].status_code == 413


@pytest.mark.parametrize("mode", penanda.MODES)
@pytest.mark.parametrize("mapel", penanda.MAPEL)
def test_every_subject_template_works(mapel, mode):
    for topik in ("", "x" * penanda.MAX_TOPIC, "aneh {k} & <b>"):
        t = client.get("/api/template", params={"mode": mode, "mapel": mapel, "topik": topik}).json()
        assert (topik or "topik ini") in t["text"]
        assert all("," not in k and k in t["text"] for k in t["keywords"])
        r = post(make_pdf(), mode, mapel=mapel, text=t["text"], keywords=",".join(t["keywords"]))[1]
        assert r.status_code == 200, r.text
        key = pymupdf.open(stream=base64.b64decode(r.json()["key"]))
        assert penanda.MAPEL[mapel]["label"] in unicodedata.normalize("NFKC", key[0].get_text())


def test_unknown_subject_rejected():
    assert client.get("/api/template", params={"mapel": "lain"}).status_code == 400
    assert post(make_pdf(), mapel="lain")[1].status_code == 400
    assert len(client.get("/api/mapel").json()) == len(penanda.MAPEL)


def key_text(r):
    doc = pymupdf.open(stream=base64.b64decode(r.json()["key"]))
    return unicodedata.normalize("NFKC", squash(" ".join(p.get_text() for p in doc)))


@pytest.mark.parametrize("marker", ["true", "false"])
@pytest.mark.parametrize("mapel", penanda.MAPEL)
def test_requirements_visible_but_secrets_only_in_teacher_sheet(mapel, marker):
    tpl = penanda.template("penanda", mapel, "banjir & rob")
    form, r = post(make_pdf(2), mapel=mapel, marker=marker, text=tpl["text"],
                   keywords=",".join(tpl["keywords"]), syarat=json.dumps(berkunci(tpl["syarat"])))
    assert r.status_code == 200, r.text
    doc = pymupdf.open(stream=base64.b64decode(r.json()["file"]))
    assert r.json()["lokasi"] == ("di halaman 1 dan 2" if marker == "true" else "")
    whole = unicodedata.normalize("NFKC", squash(" ".join(p.get_text() for p in doc)))
    extra = unicodedata.normalize("NFKC", squash(" ".join(p.get_text() for p in list(doc)[2:])))
    key = key_text(r)
    for s in tpl["syarat"]:
        assert s["text"] in extra
        assert daftar(mapel)[s["id"]]["cek"] in key and daftar(mapel)[s["id"]]["cek"] not in whole
    assert tpl["text"] not in extra
    assert (tpl["text"] in whole) == (tpl["text"] in key) == (marker == "true")
    words = extra.lower().replace(".", " ").replace(",", " ").split()
    assert not {"ai", "penanda", "deteksi", "pengecoh", "guru"} & set(words)


@pytest.mark.parametrize("syarat", ["bukan json", '[{"id": "lain", "text": "x"}]', '[{"id": "lisan", "text": " "}]', "[]"])
def test_bad_requirements_rejected(syarat):
    r = post(make_pdf(), marker="false", syarat=syarat)[1]
    assert r.status_code == 400 and isinstance(r.json()["detail"], str)


SOAL_WORD = (pathlib.Path(__file__).parent / "contoh" / "soal-esai.docx").read_bytes()


@pytest.mark.parametrize("marker", ["true", "false"])
@pytest.mark.parametrize("dengan_syarat", [True, False])
def test_word(marker, dengan_syarat):
    tpl = penanda.template("penanda", "sosiologi", "banjir & <rob>")
    syarat = tpl["syarat"] if dengan_syarat else []
    r = post(SOAL_WORD, mapel="sosiologi", marker=marker, text=tpl["text"],
             keywords=",".join(tpl["keywords"]), syarat=json.dumps(berkunci(syarat)))[1]
    if marker == "false" and not dengan_syarat:
        assert r.status_code == 400
        return
    assert r.status_code == 200, r.text
    assert r.json()["ext"] == "docx" and r.json()["previews"] == []
    out = base64.b64decode(r.json()["file"])
    teks = word.baca(out)
    assert teks.startswith(word.baca(SOAL_WORD))
    assert (tpl["text"] in teks) == (tpl["text"] in key_text(r)) == (marker == "true")
    assert all(s["text"] in teks for s in syarat)
    a, b = zipfile.ZipFile(io.BytesIO(SOAL_WORD)), zipfile.ZipFile(io.BytesIO(out))
    assert a.namelist() == b.namelist() and b.testzip() is None
    assert all(a.read(n) == b.read(n) for n in a.namelist() if n != "word/document.xml")
    assert word._buka(out)[3][-1].tag == word.W + "sectPr"


def zip_of(**files):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for name, data in files.items():
            z.writestr(name, data)
    return buf.getvalue()


def test_bad_word_rejected():
    makro = io.BytesIO(SOAL_WORD)
    with zipfile.ZipFile(makro, "a") as z:
        z.writestr("word/vbaProject.bin", b"x")
    for data in (b"PK rusak", zip_of(a="b"), makro.getvalue(), b"\xd0\xcf\x11\xe0 doc lama"):
        assert post(data)[1].status_code == 400


def test_marker_mode_has_three_distinct_traits():
    for mapel in penanda.MAPEL:
        for _ in range(30):
            k = penanda.template("penanda", mapel)["keywords"]
            assert len(set(k)) == 3
    assert all(r.status_code == 400 for r in [post(make_pdf(), keywords="")[1], post(make_pdf(), "penanda", mode="pengecoh")[1]])


def test_guide_mode_needs_no_traits():
    form, r = post(SOAL_WORD, "pembimbing")
    assert r.status_code == 200 and form["keywords"] == ""
    key = key_text(r)
    assert "jangan tuliskan esainya" in key and "Cari ciri ini" not in key
    assert "Cari ciri ini" in key_text(post(SOAL_WORD)[1])


def berkunci(syarat):
    return [{**s, "kunci": "Kasus grup kelas & ejekan" if s["butuh_kunci"] else ""} for s in syarat]


def _kelas(**ubah):
    return json.dumps([{"id": "kelas", "text": "Ceritakan kasus di kelas.", "kunci": "Kasus parkir liar", **ubah}])


def test_class_key_only_in_teacher_sheet():
    r = post(make_pdf(), marker="false", syarat=_kelas())[1]
    assert r.status_code == 200, r.text
    baca = lambda b: " ".join("".join(p.get_text() for p in pymupdf.open(stream=base64.b64decode(b), filetype="pdf")).split())
    assert "Ceritakan kasus di kelas." in baca(r.json()["file"])
    assert "parkir" not in baca(r.json()["file"])
    assert "Kasus parkir liar" in baca(r.json()["key"])


@pytest.mark.parametrize("ubah", [{"kunci": " "}, {"text": "Ceritakan kasus parkir liar."}, {"kunci": "x" * 601}])
def test_bad_class_key_rejected(ubah):
    assert post(make_pdf(), marker="false", syarat=_kelas(**ubah))[1].status_code == 400
