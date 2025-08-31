import os
import unicodedata
from PIL import Image, ImageDraw, ImageFont
from app import create_app

# Inicializa o app Flask
app = create_app()
app.app_context().push()

# Pasta onde serão salvas as imagens
image_folder = os.path.join(app.root_path, "static", "images")
os.makedirs(image_folder, exist_ok=True)

# Função para normalizar nomes de arquivos
def normalize_filename(title):
    title = unicodedata.normalize('NFKD', title).encode('ASCII', 'ignore').decode('ASCII')
    return title.lower().replace(' ', '_')

# Listas separadas de livros físicos e ebooks
books = ["Livro 1", "Livro 2"]
ebooks = ["1984", "Contagem dos Sonhos", "Americanah"]

# Fonte para escrever nos cards
try:
    font = ImageFont.truetype("arial.ttf", 24)
except:
    font = ImageFont.load_default()

# Função para gerar imagem
def generate_card(title, tipo):
    filename = f"{normalize_filename(title)}.jpg"
    path = os.path.join(image_folder, filename)

    if not os.path.exists(path):
        # Cores diferentes para livros e ebooks
        bg_color = (200, 200, 255) if tipo == "livro" else (220, 255, 220)

        img = Image.new("RGB", (300, 400), color=bg_color)
        draw = ImageDraw.Draw(img)

        # Centraliza o texto com sombra
        bbox = draw.textbbox((0, 0), title, font=font)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        x = (300 - w) / 2
        y = (400 - h) / 2

        draw.text((x + 2, y + 2), title, fill="gray", font=font)  # sombra
        draw.text((x, y), title, fill="black", font=font)         # texto principal

        img.save(path)
        print(f"✅ Card gerado para {tipo}: {title}")
    else:
        print(f"⚠ Card já existe: {title}")

# Gera cards para livros físicos
for title in books:
    generate_card(title, "livro")

# Gera cards para ebooks
for title in ebooks:
    generate_card(title, "ebook")
