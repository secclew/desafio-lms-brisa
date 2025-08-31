
from flask import Blueprint, render_template, redirect, url_for, request
from flask_login import login_required, current_user
from .extensions import db # type: ignore
from .models import Book, CartItem, Order # type: ignore

main = Blueprint("main", __name__)

# 🏠 Página inicial: lista todos os livros com imagem
@main.route("/")
def index():
    books = Book.query.all()
    return render_template("index.html", books=books )

# ➕ Adiciona livro ao carrinho
@main.route("/add_to_cart/<int:book_id>", methods=["POST"])
@login_required
def add_to_cart(book_id):
    item = CartItem.query.filter_by(user_id=current_user.id, book_id=book_id).first()
    if item:
        item.quantity += 1
    else:
        item = CartItem(user_id=current_user.id, book_id=book_id, quantity=1)
        db.session.add(item)
    db.session.commit()
    return redirect(url_for("main.index"))

# 🛒 Visualiza o carrinho
@main.route("/cart")
@login_required
def view_cart():
    items = CartItem.query.filter_by(user_id=current_user.id).all()
    total = sum(item.book.price * item.quantity for item in items)
    return render_template("cart.html", items=items, total=total)

# 💳 Finaliza o pedido
@main.route("/checkout", methods=["POST"])
@login_required
def checkout():
    items = CartItem.query.filter_by(user_id=current_user.id).all()
    if not items:
        return redirect(url_for("main.index"))

    total = sum(item.book.price * item.quantity for item in items)
    order = Order(user_id=current_user.id, total=total)
    db.session.add(order)

    for item in items:
        db.session.delete(item)
    db.session.commit()

    return f"✅ Pedido finalizado! Total: R$ {total:.2f}"
