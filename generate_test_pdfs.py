from fpdf import FPDF
import os

# Pasta onde os PDFs serão gerados
output_folder = os.path.join(os.getcwd(), "app", "ebooks_origem")
os.makedirs(output_folder, exist_ok=True)

# Lista de nomes de arquivos de teste
ebooks = [
    "livro1.pdf",
    "livro2.pdf",
    "contagem_dos_sonhos.pdf",
    "1984.pdf",
    "americanah.pdf"
]

for filename in ebooks:
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(200, 10, txt=f"Ebook de teste: {filename}", ln=True, align="C")
    file_path = os.path.join(output_folder, filename)
    pdf.output(file_path)
    print(f"✅ PDF criado: {file_path}")
