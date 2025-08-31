from flask import Blueprint, render_template, redirect, url_for, flash, session, jsonify
from flask_login import login_required, current_user
from app.models import Book, Ebook, Purchase
from app.extensions import db

main = Blueprint("main", __name__, template_folder="templates")

# 🔧 Debug: listar livros
@main.route('/debug/books')
def debug_books():
    books = Book.query.all()
    return jsonify([book.title for book in books])

# 🏠 Página inicial
@main.route("/")
def index():
    books = Book.query.all()
    ebooks = Ebook.query.all()
    return render_template("main/index.html", books=books, ebooks=ebooks)

# 👤 Área do usuário
@main.route("/home")
@login_required
def home():
    return render_template("main/home.html", user=current_user)

# 🛒 Visualização do Carrinho
@main.route("/cart")
@login_required
def cart_view():
    book_cart = session.get("cart", [])
    ebook_cart = session.get("ebook_cart", [])

    books = Book.query.filter(Book.id.in_(book_cart)).all() if book_cart else []
    ebooks = Ebook.query.filter(Ebook.id.in_(ebook_cart)).all() if ebook_cart else []

    return render_template("main/cart.html", books=books, ebooks=ebooks)

# 🧹 Esvaziar Carrinho
@main.route("/clear_cart", methods=["POST"])
@login_required
def clear_cart():
    session.pop("cart", None)
    session.pop("ebook_cart", None)
    flash("Carrinho esvaziado com sucesso!", "info")
    return redirect(url_for("main.cart_view"))

# 🛍️ Finalizar Compra
@main.route("/checkout", methods=["POST"])
@login_required
def checkout():
    book_cart = session.pop("cart", [])
    ebook_cart = session.pop("ebook_cart", [])

    # Salvar livros físicos
    for book_id in book_cart:
        existing = Purchase.query.filter_by(user_id=current_user.id, book_id=book_id).first()
        if not existing:
            purchase = Purchase(user_id=current_user.id, book_id=book_id)
            db.session.add(purchase)

    # Salvar ebooks
    for ebook_id in ebook_cart:
        existing = Purchase.query.filter_by(user_id=current_user.id, ebook_id=ebook_id).first()
        if not existing:
            purchase = Purchase(user_id=current_user.id, ebook_id=ebook_id)
            db.session.add(purchase)

    db.session.commit()
    flash("Compra finalizada com sucesso!", "success")
    return redirect(url_for("main.my_library"))

# ➕ Adicionar Livro ao Carrinho
@main.route("/add_to_cart/<int:book_id>", methods=["POST"])
@login_required
def add_to_cart(book_id):
    cart = session.get("cart", [])
    cart.append(book_id)
    session["cart"] = cart
    flash("Livro adicionado ao carrinho!", "success")
    return redirect(url_for("main.cart_view"))

# ➕ Adicionar Ebook ao Carrinho
@main.route("/add_ebook_to_cart/<int:ebook_id>", methods=["POST"])
@login_required
def add_ebook_to_cart(ebook_id):
    ebook_cart = session.get("ebook_cart", [])
    ebook_cart.append(ebook_id)
    session["ebook_cart"] = ebook_cart
    flash("Ebook adicionado ao carrinho!", "success")
    return redirect(url_for("main.cart_view"))

# 📚 Lista de Livros
@main.route("/books")
def books():
    books = Book.query.all()
    return render_template("main/books.html", books=books)

# 📖 Lista de Ebooks
@main.route("/ebooks")
def ebooks():
    ebooks = Ebook.query.all()
    return render_template("main/ebooks.html", ebooks=ebooks)

# 📘 Detalhes de um Livro
@main.route("/books/<int:book_id>")
def book_detail(book_id):
    book = Book.query.get_or_404(book_id)
    return render_template("main/bookdetail.html", book=book)

# 📖 Detalhes de um Ebook
@main.route("/ebooks/<int:ebook_id>")
def ebook_detail(ebook_id):
    ebook = Ebook.query.get_or_404(ebook_id)
    return render_template("main/ebookdetail.html", ebook=ebook)

# 📚 Biblioteca unificada: livros e ebooks comprados
@main.route("/my_library")
@login_required
def my_library():
    purchases = Purchase.query.filter_by(user_id=current_user.id).all()
    items = []
    for p in purchases:
        if p.ebook:
            items.append(p.ebook)
        elif p.book:
            items.append(p.book)
    return render_template("main/my_library.html", items=items)

# 📥 Download fictício de Ebook
@main.route("/download_ebook/<int:ebook_id>")
@login_required
def download_ebook(ebook_id):
    purchase = Purchase.query.filter_by(user_id=current_user.id, ebook_id=ebook_id).first()
    if not purchase:
        flash("Você não tem acesso a este ebook.", "danger")
    else:
        ebook = purchase.ebook
        flash(f"Download de '{ebook.title}' iniciado com sucesso!", "success")
    
    # Redireciona para a biblioteca, que já vai mostrar todos os itens
    return redirect(url_for("main.my_library"))

