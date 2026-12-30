# سامانه استخراج اطلاعات از اسناد با Python و FastAPI

یک پروژه ساده و کاربردی با `Python` و `FastAPI` برای دریافت فایل‌های `PDF` و `TXT`، استخراج متن و شناسایی اطلاعات کلیدی (نام و نام خانوادگی، شماره دانشجویی، کد ملی، تاریخ، شماره فاکتور و مبلغ) به‌صورت `JSON`.

## اجرا در GitHub Codespaces (بدون نیاز به نصب روی سیستم)

1. روی دکمه سبز رنگ **Code** در بالای صفحه ریپازیتوری کلیک کنید.
2. تب **Codespaces** را انتخاب کنید و روی **Create codespace on main** بزنید.
3. پس از باز شدن محیط `VS Code` در مرورگر، تمام کتابخانه‌ها به‌صورت خودکار نصب می‌شوند.
4. در ترمینال پایین صفحه، دستور زیر را اجرا کنید:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

5. روی پیامی که برای باز کردن پورت `8000` نمایش داده می‌شود کلیک کنید (یا از تب **Ports** آدرس پورت `8000` را باز کنید) و به انتهای آدرس `/docs` اضافه کنید.

## آزمایش برنامه در Swagger UI

1. در صفحه `/docs` بخش `POST /extract` را باز کنید.
2. روی **Try it out** کلیک کنید.
3. روی **Choose File** بزنید و فایل نمونه `documents/sample.txt` (یا یک فایل `PDF` متنی) را انتخاب کنید.
4. روی **Execute** کلیک کنید و خروجی `JSON` را در بخش **Response body** ببینید.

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

سپس آدرس `http://127.0.0.1:8000/docs` را در مرورگر باز کنید.
