# 🤝 Contributing to File Converter Django

Thank you for considering contributing to this project!

We welcome contributions that improve stability, performance, security, and feature coverage.

---

## 🚀 How to Contribute

### 1️⃣ Fork the Repository

Click the "Fork" button on GitHub and clone your fork:


git clone https://github.com/YOUR-USERNAME/file-converter-django.git

cd file-converter-django


---

### 2️⃣ Create a Feature Branch

Always create a new branch before making changes:


git checkout -b feature/your-feature-name


Examples:
- feature/add-new-conversion
- fix/pdf-to-word-bug
- improve/security-cleanup

---

### 3️⃣ Install Dependencies

Make sure you are using a virtual environment:


python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt


---

### 4️⃣ Follow Coding Standards

- Use clear and descriptive variable names
- Keep functions modular
- Add comments where necessary
- Avoid hardcoding paths
- Ensure compatibility with Windows & Linux

---

### 5️⃣ Test Before Submitting

Run the development server:


python manage.py runserver


Test:
- JPG → PDF
- Office → PDF
- PDF → Word
- PDF → Excel
- PDF → PowerPoint
- PDF → JPG

Make sure:
- No errors in console
- No broken file outputs
- Cleanup works properly

---

### 6️⃣ Commit Properly

Use clear commit messages:


git commit -m "Fix: improved PDF to Word stability"


Avoid vague messages like:

update
fix bug


---

### 7️⃣ Push & Open Pull Request


git push origin feature/your-feature-name


Then open a Pull Request on GitHub.

---

## 📌 Contribution Areas

We especially welcome improvements in:

- Performance optimization
- Memory handling improvements
- Better PDF text extraction
- Security hardening
- Linux/Mac compatibility
- UI/UX improvements
- Docker support
- Async processing (Celery / Redis)

---

## 🛡 Security Issues

If you discover a security vulnerability, please open a private issue instead of a public one.

---

Thank you for helping make this project better 🚀
