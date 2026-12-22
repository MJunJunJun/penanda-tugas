import base64
import threading
from pathlib import Path

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, TypeAdapter, ValidationError

import cek
import penanda

MAX_BYTES = 20 * 1024 * 1024
STATIC = Path(__file__).parent / "static"
_lock = threading.Lock()  # PyMuPDF tidak aman dipakai banyak thread sekaligus


class Syarat(BaseModel):
    id: str
    text: str
    kunci: str = ""


_syarat = TypeAdapter(list[Syarat])

app = FastAPI(title="Penanda Tugas")
app.mount("/static", StaticFiles(directory=STATIC), name="static")


@app.get("/")
def index():
    return FileResponse(STATIC / "index.html")


@app.get("/cek")
def halaman_cek():
    return FileResponse(STATIC / "cek.html")


@app.get("/api/mapel")
def get_mapel():
    return [{"id": id, "label": m["label"]} for id, m in penanda.MAPEL.items()]


@app.get("/api/template")
def get_template(mode: str = "penanda", mapel: str = "umum", topik: str = ""):
    try:
        return penanda.template(mode, mapel, topik)
    except penanda.PdfError as e:
        raise HTTPException(400, str(e))


@app.post("/api/process")
def process(file: UploadFile = File(), mode: str = Form("penanda"), text: str = Form(""),
            keywords: str = Form(""), mapel: str = Form("umum"),
            marker: bool = Form(False), syarat: str = Form("[]")):
    if mode not in penanda.MODES:
        raise HTTPException(400, "Mode tidak dikenal.")
    if mapel not in penanda.MAPEL:
        raise HTTPException(400, "Mata pelajaran tidak dikenal.")
    try:
        pilihan = [s.model_dump() for s in _syarat.validate_json(syarat)]
    except ValidationError:
        raise HTTPException(400, "Daftar syarat tidak valid.")
    data = file.file.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise HTTPException(413, "Ukuran file maksimal 20 MB.")
    try:
        with _lock:
            result = penanda.process(data, mode, mapel, text if marker else None, keywords.split(","), pilihan)
            key = penanda.key_sheet(file.filename or "tugas.pdf", mode, mapel, result)
    except penanda.PdfError as e:
        raise HTTPException(400, str(e))
    b64 = lambda b: base64.b64encode(b).decode()
    return {"file": b64(result["file"]), "ext": result["ext"], "key": b64(key), "previews": [b64(p) for p in result["previews"]],
            "lokasi": result["lokasi"], "scanned": result["scanned"]}


@app.post("/api/cek")
def cek_jawaban(files: list[UploadFile] = File(), ciri: str = Form(""), soal: UploadFile | None = File(None)):
    if len(files) > cek.MAX_FILES:
        raise HTTPException(400, f"Maksimal {cek.MAX_FILES} jawaban sekali cek.")
    sisa = 3 * MAX_BYTES
    isi = []
    for f in [*files, *([soal] if soal else [])]:
        data = f.file.read(sisa + 1)
        sisa -= len(data)
        if sisa < 0:
            raise HTTPException(413, "Total ukuran file maksimal 60 MB.")
        isi.append((f.filename or "tanpa nama", data))
    file_soal = isi.pop() if soal else None
    try:
        with _lock:
            return cek.periksa(isi, ciri.split(","), file_soal)
    except penanda.PdfError as e:
        raise HTTPException(400, str(e))
