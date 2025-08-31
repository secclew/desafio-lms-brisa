from app import create_app
from app.extensions import db
from app.models import User, Book

app = create_app()
app.app_context().push()

db.create_all()

# Admin
if not User.query.filter_by(username="Eduardo").first():
    admin = User(username="Eduardo", email="eduardo@example.com", is_admin=True)
    admin.set_password("senha_segura123")
    db.session.add(admin)
    db.session.commit()

# Livros e eBooks
if Book.query.count() == 0:
    books = [
        # Livros físicos
        Book(title="1000_Tatoos", author="Henk Schiffmacher", price=100.00, is_ebook=False, file_name=None, image_filename="1000_tatoos.jpg", genre="Foto"),
        Book(title="1984", author="George Orwell", price=99.00, is_ebook=False, file_name=None, image_filename="1984.jpg", genre="Ficção"),
        Book(title="Americanah", author="Chimamanda Ngozi Adichie", price=800.00, is_ebook=False, file_name=None, image_filename="americanah.jpg", genre="Ficção"),
        Book(title="Leitura_De_Verão", author="Emily Henry", price=120.00, is_ebook=False, file_name=None, image_filename="leitura_de_verao.jpg", genre="Ficção"),
        Book(title="Contagem_Dos_Sonhos", author="Chimamanda Ngozi Adichie", price=70.00, is_ebook=False, file_name=None, image_filename="contagem_dos_sonhos.jpg", genre="Ficção"),

        # eBooks
        Book(title="1000_Tatoos", author="Henk Schiffmacher", price=100.00, is_ebook=True, file_name="1000_tatoos.pdf", image_filename=None, genre="Foto"),
        Book(title="1984", author="George Orwell", price=45.00, is_ebook=True, file_name="1984.pdf", image_filename=None, genre="Ficção"),
        Book(title="Americanah", author="Chimamanda Ngozi Adichie", price=70.00, is_ebook=True, file_name="americanah.pdf", image_filename=None, genre="Ficção"),
        Book(title="Leitura_De_Verão", author="Emily Henry", price=45.00, is_ebook=True, file_name="leitura_de_verao.pdf", image_filename=None, genre="Ficção"),
        Book(title="Contagem_Dos_Sonhos", author="Chimamanda Ngozi Adichie", price=70.00, is_ebook=True, file_name="contagem_dos_sonhos.pdf", image_filename=None, genre="Ficção"),
    ]

    # Adicionando ao banco sem duplicatas
    for book in books:
        existing = Book.query.filter_by(title=book.title, author=book.author, is_ebook=book.is_ebook).first()
        if not existing:
            db.session.add(book)
    db.session.commit()
