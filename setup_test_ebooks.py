import os
import shutil
from fpdf import FPDF
from app import create_app
from app.extensions import db
from app.models import Book

# --- Configura app e banco ---
app = create_app()
app.app_context().push()

# --- Pastas ---
source_folder = os.path.join(app.root_path, "ebooks_origem")
dest_folder = os.path.join(app.root_path, "static", "ebooks")
image_folder = os.path.join(app.root_path, "static", "images")

os.makedirs(source_folder, exist_ok=True)
os.makedirs(dest_folder, exist_ok=True)
os.makedirs(image_folder, exist_ok=True)

# --- Lista de ebooks de teste ---
ebooks = [
    {"file_name": "livro1.pdf", "title": "Livro 1", "author": "Autor 1", "price": 29.90, "image": "livro1.jpg"},
    {"file_name": "livro2.pdf", "title": "Livro 2", "author": "Autor 2", "price": 39.90, "image": "livro2.jpg"},
    {"file_name": "1984.pdf", "title": "1984", "author": "George Orwell", "price": 49.90, "image": "1984.jpg"},
    {"file_name": "contagem_dos_sonhos.pdf", "title": "Contagem dos Sonhos", "author": "Autor X", "price": 34.90, "image": "contagem_dos_sonhos.jpg"},
    {"file_name": "americanah.pdf", "title": "Americanah", "author": "Chimamanda Ngozi Adichie", "price": 59.90, "image": "americanah.jpg"}
]

# --- Gerar PDFs de teste ---
for ebook in ebooks:
    pdf_path = os.path.join(source_folder, ebook["file_name"])
    if not os.path.exists(pdf_path):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", "B", 16)
        pdf.cell(200, 10, txt=f"Ebook de teste: {ebook['title']}", ln=True, align="C")
        pdf.output(pdf_path)
        print(f"✅ PDF gerado: {pdf_path}")

# --- Copiar PDFs para static/ebooks ---
for ebook in ebooks:
    src = os.path.join(source_folder, ebook["file_name"])
    dst = os.path.join(dest_folder, ebook["file_name"])
    shutil.copy2(src, dst)
    print(f"✅ Copiado para static/ebooks: {dst}")

# --- Associar imagens (se existirem) e criar registro no banco ---
for ebook in ebooks:
    # Verifica se já existe no banco
    book = Book.query.filter_by(file_name=ebook["file_name"]).first()
    if not book:
        book = Book(
            title=ebook["title"],
            author=ebook["author"],
            price=ebook["price"],
            is_ebook=True,
            file_name=ebook["file_name"],
            image=ebook["image"] if ebook["image"] else "default.jpg"
        )
        db.session.add(book)
        db.session.commit()
        print(f"💾 Livro adicionado no banco: {ebook['title']}")
    else:
        print(f"⚠ Livro já existe: {ebook['title']}")
