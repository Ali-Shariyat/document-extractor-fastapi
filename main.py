from fastapi import FastAPI, UploadFile, File, HTTPException
import pymupdf
import re

app = FastAPI(
    title="Document Information Extractor",
    description="API for extracting information from PDF and TXT documents",
    version="1.0.0",
)


def extract_pdf_text(content: bytes) -> str:
    """استخراج متن از فایل PDF"""
    document = pymupdf.open(stream=content, filetype="pdf")
    try:
        text = "\n".join(page.get_text() for page in document)
    finally:
        document.close()
    return text


def extract_txt_text(content: bytes) -> str:
    """استخراج متن از فایل TXT"""
    return content.decode("utf-8-sig")


def extract_information(text: str) -> dict:
    """استخراج اطلاعات مشخص از متن با استفاده از عبارت‌های منظم (Regex)"""
    information = {}

    # نام و نام خانوادگی
    name = re.search(r"نام(?:\s*و\s*نام\s*خانوادگی)?\s*[:：]?\s*([^\n\r]+)", text)
    if name:
        information["name"] = name.group(1).strip()

    # شماره دانشجویی
    student_id = re.search(r"شماره\s*دانشجویی\s*[:：]?\s*([0-9۰-۹]+)", text)
    if student_id:
        information["student_id"] = student_id.group(1).strip()

    # کد ملی
    national_id = re.search(r"کد\s*ملی\s*[:：]?\s*([0-9۰-۹]{10})", text)
    if national_id:
        information["national_id"] = national_id.group(1).strip()

    # تاریخ
    date = re.search(r"تاریخ\s*[:：]?\s*([0-9۰-۹/.-]+)", text)
    if date:
        information["date"] = date.group(1).strip()

    # شماره فاکتور (اختیاری)
    invoice_number = re.search(r"شماره\s*فاکتور\s*[:：]?\s*([0-9۰-۹A-Za-z-]+)", text)
    if invoice_number:
        information["invoice_number"] = invoice_number.group(1).strip()

    # مبلغ (اختیاری)
    amount = re.search(r"مبلغ\s*[:：]?\s*([0-9۰-۹,،.]+\s*(?:ریال|تومان)?)", text)
    if amount:
        information["amount"] = amount.group(1).strip()

    return information


@app.get("/")
def home():
    return {
        "message": "Document Extractor API is running",
        "docs_url": "/docs",
    }


@app.post("/extract")
async def extract_document(file: UploadFile = File(...)):
    filename = file.filename or ""

    if not filename.lower().endswith((".pdf", ".txt")):
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported",
        )

    content = await file.read()
    if not content:
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty",
        )

    try:
        if filename.lower().endswith(".pdf"):
            text = extract_pdf_text(content)
        else:
            text = extract_txt_text(content)
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Could not read the document",
        )

    information = extract_information(text)

    return {
        "filename": filename,
        "extracted_information": information,
        "full_text": text,
    }
