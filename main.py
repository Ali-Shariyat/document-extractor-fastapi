from pathlib import Path
import re

import pymupdf
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse

app = FastAPI(
    title="Document Information Extractor",
    description="API for extracting information from PDF and TXT documents",
    version="1.0.0",
)

INDEX_FILE = Path(__file__).parent / "static" / "index.html"


def extract_pdf_text(content: bytes) -> str:
    """استخراج متن از فایل PDF"""
    with pymupdf.open(stream=content, filetype="pdf") as document:
        return "\n".join(page.get_text() for page in document)


def extract_txt_text(content: bytes) -> str:
    """استخراج متن از فایل TXT"""
    return content.decode("utf-8-sig")


def extract_information(text: str) -> dict:
    """استخراج اطلاعات کلیدی از متن با Regex"""
    # حذف کاراکترهای نامرئی جهت‌دهی (BiDi) که در برخی PDFهای فارسی وجود دارند
    clean_text = re.sub(r"[\u200e\u200f\u202a-\u202e\u2066-\u2069]", "", text)

    patterns = {
        "name": r"نام(?:\s*و\s*نام\s*خانوادگی)?\s*[:：]?\s*([^\n\r]+)",
        "student_id": r"شماره\s*دانشجویی\s*[:：]?\s*([0-9۰-۹]+)",
        "national_id": r"کد\s*ملی\s*[:：]?\s*([0-9۰-۹]{10})",
        "date": r"تاریخ\s*[:：]?\s*([0-9۰-۹/.-]+)",
    }

    information = {}
    for key, pattern in patterns.items():
        match = re.search(pattern, clean_text)
        if match:
            information[key] = match.group(1).strip()

    return information


@app.get("/")
def home():
    return FileResponse(INDEX_FILE)


@app.post("/extract")
async def extract_document(file: UploadFile = File(...)):
    filename = file.filename or ""

    if not filename.lower().endswith((".pdf", ".txt")):
        raise HTTPException(
            status_code=400,
            detail="فقط فایل‌های PDF و TXT پشتیبانی می‌شوند.",
        )

    content = await file.read()
    if not content:
        raise HTTPException(
            status_code=400,
            detail="فایل ارسال‌شده خالی است.",
        )

    try:
        if filename.lower().endswith(".pdf"):
            text = extract_pdf_text(content)
        else:
            text = extract_txt_text(content)
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="امکان خواندن محتوای این فایل وجود ندارد.",
        )

    return {
        "filename": filename,
        "extracted_information": extract_information(text),
        "full_text": text,
    }
