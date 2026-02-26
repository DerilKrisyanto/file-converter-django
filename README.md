![Django](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![LibreOffice](https://img.shields.io/badge/LibreOffice-Headless-18A303)
![Poppler](https://img.shields.io/badge/Poppler-PDF%20Engine-555555)
![PDF Support](https://img.shields.io/badge/PDF-Conversion-critical)
![License](https://img.shields.io/badge/License-MIT-success)

# 🚀 File Converter Django
A powerful web-based file converter built with Django that supports multiple document and image conversions using LibreOffice, Poppler, and Python-based processing libraries.

# 📌 Overview
File Converter Django adalah aplikasi berbasis web yang memungkinkan pengguna melakukan konversi file langsung melalui browser.
Project ini dirancang untuk:
✔️ Cepat
✔️ Stabil
✔️ 100% Self-hosted
✔️ Tidak menggunakan API berbayar
✔️ Cocok untuk production & shared hosting (dengan penyesuaian)

# 🎯 Supported Conversions
## ✅ Image & Office → PDF
JPG → PDF
Word → PDF
Excel → PDF
PowerPoint → PDF

## ✅ PDF → Format Lain
PDF → JPG
PDF → Word
PDF → Excel
PDF → PowerPoint

# 🛠 Technology Stack
Python 3
Django
LibreOffice (Headless mode)
Poppler
Pillow
pdf2image
pdf2docx
pdfplumber
openpyxl
python-pptx
OpenCV
NumPy

# 🧰 REQUIREMENTS
Pastikan sistem Anda memiliki:
Software	Required
Python 3.9+	✅
pip	✅
LibreOffice	✅
Poppler	✅
Git	✅

# ⚙️ FULL INSTALLATION GUIDE
## 1️⃣ Clone Repository
Buka CMD / Terminal:

git clone https://github.com/derilkrisyanto/file-converter-django.git
cd file-converter-django

## 2️⃣ Check Python Installation
Pastikan Python terinstall:
python --version
pip --version

Jika belum ada, download dari:
👉 https://www.python.org/downloads/

Saat install Python:
✔️ Centang Add Python to PATH

## 3️⃣ Create Virtual Environment
Di dalam folder project:
python -m venv venv

Aktifkan
- Windows:
venv\Scripts\activate
- Mac/Linux:
source venv/bin/activate

Jika berhasil, akan muncul:
(venv)

## 4️⃣ Install Required Python Libraries
Jalankan:
pip install django
pip install rembg
pip install opencv-python
pip install numpy
pip install pillow
pip install pdf2image pdf2docx pdfplumber openpyxl python-pptx

Atau jika tersedia requirements.txt:

pip install -r requirements.txt

## 5️⃣ Install LibreOffice (WAJIB)
Download:
👉 https://www.libreoffice.org/download/download/

Install seperti biasa.

Setelah install, pastikan lokasi:
C:\Program Files\LibreOffice\program\soffice.exe

Jika berbeda, ubah di file:
myapp/services/file_converter.py

Bagian:
SOFFICE_PATH = r"C:\Program Files\LibreOffice\program\soffice.exe"
## 6️⃣ Install Poppler (WAJIB untuk PDF → JPG & PPT)

Download Poppler Windows binary:
👉 https://github.com/oschwartz10612/poppler-windows/releases

Ekstrak ke:
C:\poppler-xx\

Contoh:
C:\poppler-25.12.0\

Lalu pastikan path berikut benar di:
POPPLER_PATH = r"C:\poppler-25.12.0\Library\bin"

Jika berbeda, sesuaikan.

## 7️⃣ Setup Django Project Structure
Jika Anda clone project lengkap, lewati langkah ini.

Jika setup manual:
django-admin startproject core .
python manage.py startapp myapp

Tambahkan di:
core/settings.py
INSTALLED_APPS = [
    ...
    'myapp',
]

## 8️⃣ Configure Static & Media
Tambahkan di core/settings.py:
import os

STATIC_URL = 'static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

STATICFILES_DIRS = [
    BASE_DIR / 'myapp' / 'static',
]

## 9️⃣ Setup URL Routing
core/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('myapp.urls')),
]

if settings.DEBUG:
    urlpatterns += static('media/file_converter/', document_root='media/file_converter')
myapp/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.file_converter, name="file_converter"),
    path("cv/process/", views.converter_process),
    path("cv/file/<str:filename>/", views.converter_download),
    path("cv/cleanup/", views.converter_cleanup),
]

## 🔟 Run Database Migration
python manage.py migrate
### 1️⃣1️⃣ Create Admin User
python manage.py createsuperuser
### 1️⃣2️⃣ Collect Static Files
python manage.py collectstatic
### 1️⃣3️⃣ Run Development Server
python manage.py runserver

Buka browser:
http://127.0.0.1:8000/

Admin panel:
http://127.0.0.1:8000/admin/
# 🧠 How Conversion Works Internally
Office → PDF
Menggunakan LibreOffice headless mode.

PDF → JPG
Menggunakan Poppler + pdf2image.

PDF → Word
Menggunakan pdf2docx.

PDF → Excel
Menggunakan pdfplumber + openpyxl.

PDF → PowerPoint
Menggunakan Poppler convert page → image → slide.

# 🔐 Security Notes
File disimpan sementara di media/file_converter/
File otomatis dihapus setelah download
Tidak ada penyimpanan permanen

# 💎 Advantages
✔️ 100% self-hosted
✔️ Tidak perlu API eksternal
✔️ Mendukung banyak format
✔️ UI modern
✔️ Mudah dikembangkan
✔️ Cocok untuk server lokal maupun VPS

# ⚠️ Troubleshooting
Error: LibreOffice failed
Pastikan path SOFFICE_PATH benar

Coba test manual di CMD:
"C:\Program Files\LibreOffice\program\soffice.exe" --version
Error: Poppler not found

Pastikan POPPLER_PATH benar
Pastikan folder Library/bin ada file .dll

# 📂 Project Structure
file-converter-django/
│
├── core/
├── myapp/
│   ├── services/
│   ├── static/
│   ├── templates/
│   ├── views.py
│   └── urls.py
│
├── media/
├── manage.py
└── README.md
# 📜 License
Open-source project for educational and production use.

# 👨‍💻 Author
Developed with Django & Python.
