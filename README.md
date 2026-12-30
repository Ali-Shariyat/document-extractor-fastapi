# سامانه استخراج اطلاعات از اسناد با Python و FastAPI

یک پروژه ساده و کاربردی با `Python` و `FastAPI` برای دریافت فایل‌های `PDF` و `TXT`، استخراج متن و شناسایی اطلاعات کلیدی (نام و نام خانوادگی، شماره دانشجویی، کد ملی و تاریخ).

این پروژه هم یک **فرم وب فارسی و ساده** در صفحه اصلی (`/`) دارد و هم مستندات تعاملی **`Swagger UI`** در مسیر `/docs`.

## ساختار پروژه

- `main.py` — کد اصلی سرور `FastAPI` و منطق استخراج متن و اطلاعات
- `static/index.html` — فرم وب فارسی برای آپلود فایل و نمایش نتیجه
- `documents/sample.txt` — فایل متنی نمونه برای آزمایش
- `requirements.txt` — کتابخانه‌های موردنیاز (`fastapi`, `uvicorn`, `pymupdf`, `python-multipart`)
- `.devcontainer/devcontainer.json` — تنظیمات آماده برای `GitHub Codespaces`

## اجرا در GitHub Codespaces (بدون نیاز به نصب روی سیستم)

1. روی دکمه سبز رنگ **Code** در بالای صفحه ریپازیتوری کلیک کنید.
2. تب **Codespaces** را انتخاب کنید و روی **Create codespace on main** بزنید.
3. پس از باز شدن محیط `VS Code` در مرورگر، کتابخانه‌ها به‌صورت خودکار نصب می‌شوند.
4. در ترمینال دستور زیر را اجرا کنید:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

5. صفحه وب برنامه به‌صورت خودکار باز می‌شود (یا از تب **Ports** آدرس پورت `8000` را باز کنید).
6. فایل `documents/sample.txt` را آپلود کنید و نتیجه را ببینید.

برای دیدن مستندات API هم می‌توانید `/docs` را به انتهای آدرس اضافه کنید یا از لینک پایین صفحه استفاده کنید.

## اجرای محلی (روی سیستم خودتان)

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux / macOS:
source venv/bin/activate

pip install -r requirements.txt
uvicorn main:app --reload
```

سپس آدرس `http://127.0.0.1:8000` را در مرورگر باز کنید.
