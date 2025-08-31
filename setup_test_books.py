import os
import shutil
from fpdf import FPDF
from app import create_app
from app.extensions import db
from app.models import Book

# --- Inicializa o app ---
app = create_app()
app.app_context().push()

# --- Pastas ---
ebook_dest = os.path.join(app.root_path, "static", "ebooks")
image_folder = os.path.join(app.root_path, "static", "images")

os.makedirs(ebook_dest, exist_ok=True)
os.makedirs(image_folder, exist_ok=True)

# --- Lista de livros físicos ---
books = [
    {"title": "Livro 1", "author": "Autor 1", "price": 29.90, "image": "livro1.jpg"},
    {"title": "Livro 2", "author": "Autor 2", "price": 39.90, "image": "livro2.jpg"},
    {"title": "1984", "author": "George Orwell", "price": 49.90, "image": "1984.jpg"},
    {"title": "Contagem dos Sonhos", "author": "Autor X", "price": 34.90, "image": "contagem_dos_sonhos.jpg"},
    {"title": "Americanah", "author": "Chimamanda Ngozi Adichie", "price": 59.90, "image": "americanah.jpg"}
]

# --- Lista de ebooks ---
ebooks = [
    {"file_name": "livro1.pdf", "title": "Livro 1", "author": "Autor 1", "price": 29.90, "image": "livro1.jpg"},
    {"file_name": "livro2.pdf", "title": "Livro 2", "author": "Autor 2", "price": 39.90, "image": "livro2.jpg"},
    {"file_name": "1984.pdf", "title": "1984", "author": "George Orwell", "price": 49.90, "image": "1984.jpg"},
    {"file_name": "contagem_dos_sonhos.pdf", "title": "Contagem dos Sonhos", "author": "Autor X", "price": 34.90, "image": "contagem_dos_sonhos.jpg"},
    {"file_name": "americanah.pdf", "title": "Americanah", "author": "Chimamanda Ngozi Adichie", "price": 59.90, "image": "americanah.jpg"}
]

# --- Gerar PDFs de teste para ebooks ---
for ebook in ebooks:
    pdf_path = os.path.join(ebook_dest, ebook["file_name"])
    if not os.path.exists(pdf_path):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", "B", 16)
        pdf.cell(200, 10, txt=f"Ebook de teste: {ebook['title']}", ln=True, align="C")
        pdf.output(pdf_path)
        print(f"✅ PDF gerado: {pdf_path}")

# --- Adicionar livros físicos ao banco ---
for book_data in books:
    book = Book.query.filter_by(title=book_data["title"]).first()
    if not book:
        book = Book(
            title=book_data["title"],
            author=book_data["author"],
            price=book_data["price"],
            is_ebook=False,
            image=book_data.get("image", "default.jpg")
        )
        db.session.add(book)
        db.session.commit()
        print(f"💾 Livro físico adicionado: {book.title}")
    else:
        print(f"⚠ Livro físico já existe: {book.title}")

# --- Adicionar ebooks ao banco ---
for ebook_data in ebooks:
    book = Book.query.filter_by(file_name=ebook_data["file_name"]).first()
    if not book:
        book = Book(
            title=ebook_data["title"],
            author=ebook_data["author"],
            price=ebook_data["price"],
            is_ebook=True,
            file_name=ebook_data["file_name"],
            image=ebook_data.get("image", "default.jpg")
        )
        db.session.add(book)
        db.session.commit()
        print(f"💾 Ebook adicionado: {book.title}")
    else:
        print(f"⚠ Ebook já existe: {book.title}")
