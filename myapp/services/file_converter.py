import os
import uuid
import subprocess
import time
from PIL import Image
from pdf2image import convert_from_path
from pdf2docx import Converter
import pdfplumber
from openpyxl import Workbook

CONVERTER_DIR = os.path.abspath("media/file_converter")
os.makedirs(CONVERTER_DIR, exist_ok=True)

SOFFICE_PATH = r"C:\Program Files\LibreOffice\program\soffice.exe"
POPPLER_PATH = r"C:\poppler-25.12.0\Library\bin"


# ==============================
# VALID EXTENSIONS
# ==============================
def allowed_extensions(conversion_type):
    return {
        "jpg_to_pdf": [".jpg", ".jpeg", ".png"],
        "word_to_pdf": [".doc", ".docx"],
        "excel_to_pdf": [".xls", ".xlsx", ".csv"],
        "ppt_to_pdf": [".ppt", ".pptx"],
        "pdf_to_jpg": [".pdf"],
        "pdf_to_word": [".pdf"],
        "pdf_to_excel": [".pdf"],
        "pdf_to_ppt": [".pdf"],
    }.get(conversion_type, [])


# ==============================
# MAIN CONVERTER
# ==============================
def convert_file(file, conversion_type):

    ext = os.path.splitext(file.name)[1].lower()

    if ext not in allowed_extensions(conversion_type):
        raise Exception("Invalid file type for selected conversion")

    session_id = str(uuid.uuid4())
    input_path = os.path.join(CONVERTER_DIR, f"{session_id}_input{ext}")

    # Save uploaded file
    with open(input_path, "wb+") as dest:
        for chunk in file.chunks():
            dest.write(chunk)

    # ==========================================
    # JPG → PDF
    # ==========================================
    if conversion_type == "jpg_to_pdf":

        output_path = os.path.join(CONVERTER_DIR, f"{session_id}.pdf")

        img = Image.open(input_path).convert("RGB")
        img.save(output_path, "PDF", resolution=100.0)

        return session_id, [f"{session_id}.pdf"]

    # ==========================================
    # OFFICE → PDF
    # ==========================================
    if conversion_type in ["word_to_pdf", "excel_to_pdf", "ppt_to_pdf"]:

        result = subprocess.run([
            SOFFICE_PATH,
            "--headless",
            "--nologo",
            "--nodefault",
            "--nolockcheck",
            "--norestore",
            "--convert-to", "pdf",
            "--outdir", CONVERTER_DIR,
            input_path
        ], capture_output=True, text=True)

        if result.returncode != 0:
            raise Exception("LibreOffice conversion error")

        base_name = os.path.splitext(os.path.basename(input_path))[0]
        generated_file = os.path.join(CONVERTER_DIR, base_name + ".pdf")

        # wait max 5 seconds (LibreOffice kadang async)
        for _ in range(10):
            if os.path.exists(generated_file):
                break
            time.sleep(0.5)

        if not os.path.exists(generated_file):
            raise Exception("LibreOffice failed to create PDF")

        final_name = f"{session_id}.pdf"
        final_path = os.path.join(CONVERTER_DIR, final_name)

        os.replace(generated_file, final_path)

        return session_id, [final_name]

    # ==========================================
    # PDF → JPG
    # ==========================================
    if conversion_type == "pdf_to_jpg":

        images = convert_from_path(
            input_path,
            poppler_path=POPPLER_PATH
        )

        if not images:
            raise Exception("Poppler failed to read PDF")

        output_files = []

        for i, img in enumerate(images):
            name = f"{session_id}_page{i+1}.jpg"
            path = os.path.join(CONVERTER_DIR, name)
            img.save(path, "JPEG")
            output_files.append(name)

        return session_id, output_files

    # ==========================================
    # PDF → WORD
    # ==========================================
    if conversion_type == "pdf_to_word":

        output_path = os.path.join(CONVERTER_DIR, f"{session_id}.docx")

        cv = Converter(input_path)
        cv.convert(output_path, start=0, end=None)
        cv.close()

        if not os.path.exists(output_path):
            raise Exception("Failed converting PDF to Word")

        return session_id, [f"{session_id}.docx"]


    # ==========================================
    # PDF → EXCEL
    # ==========================================
    if conversion_type == "pdf_to_excel":

        output_path = os.path.join(CONVERTER_DIR, f"{session_id}.xlsx")

        wb = Workbook()
        ws = wb.active

        with pdfplumber.open(input_path) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    lines = text.split("\n")
                    for row_index, line in enumerate(lines, start=1):
                        ws.cell(row=row_index, column=1, value=line)

        wb.save(output_path)

        if not os.path.exists(output_path):
            raise Exception("Failed converting PDF to Excel")

        return session_id, [f"{session_id}.xlsx"]


    # ==========================================
    # PDF → POWERPOINT
    # ==========================================
    if conversion_type == "pdf_to_ppt":

        from pptx import Presentation
        from pptx.util import Inches

        output_path = os.path.join(CONVERTER_DIR, f"{session_id}.pptx")

        prs = Presentation()

        images = convert_from_path(input_path, poppler_path=POPPLER_PATH)

        for img in images:
            slide = prs.slides.add_slide(prs.slide_layouts[5])

            img_path = os.path.join(CONVERTER_DIR, f"{uuid.uuid4()}.jpg")
            img.save(img_path, "JPEG")

            slide.shapes.add_picture(
                img_path,
                Inches(1),
                Inches(1),
                width=Inches(8)
            )

            os.remove(img_path)

        prs.save(output_path)

        if not os.path.exists(output_path):
            raise Exception("Failed converting PDF to PowerPoint")

        return session_id, [f"{session_id}.pptx"]
