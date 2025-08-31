from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.forms import BookForm, EbookForm
from app.models import Book, Ebook
from app.extensions import db
from functools import wraps

# Criação do Blueprint
admin = Blueprint("admin", __name__, url_prefix="/admin")

# 🔒 Decorator para restringir acesso a admins
def admin_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated or not getattr(current_user, "is_admin", False):
            flash("Acesso restrito a administradores!", "danger")
            return redirect(url_for("main.index"))
        return func(*args, **kwargs)
    return wrapper

# 📊 Painel do Administrador
@admin.route("/")
@login_required
@admin_required
def dashboard():
    books = Book.query.all()
    ebooks = Ebook.query.all()
    return render_template("admin/dashboard.html", books=books, ebooks=ebooks)

# 📚 Adicionar Livro Físico
@admin.route("/add_book", methods=["GET", "POST"])
@login_required
@admin_required
def add_book():
    form = BookForm()
    if form.validate_on_submit():
        try:
            price = float(str(form.price.data).replace(',', '.'))
            book = Book(
                title=form.title.data,
                author=form.author.data,
                price=price,
                description=form.description.data,
                genre=form.genre.data   # ✅ Adicionado gênero
            )
            db.session.add(book)
            db.session.commit()
            flash("✅ Livro físico adicionado com sucesso!", "success")
            return redirect(url_for("admin.dashboard"))
        except ValueError:
            flash("❌ Preço inválido. Use ponto ou vírgula corretamente.", "danger")
    elif request.method == "POST":
        print("❌ Erros no formulário de livro:", form.errors)
        flash("❌ Erro ao adicionar livro. Verifique os campos preenchidos.", "danger")
    return render_template("admin/add_book.html", form=form)

# 📖 Adicionar Ebook
@admin.route("/add_ebook", methods=["GET", "POST"])
@login_required
@admin_required
def add_ebook():
    form = EbookForm()
    if form.validate_on_submit():
        try:
            price = float(str(form.price.data).replace(',', '.'))
            ebook = Ebook(
                title=form.title.data,
                author=form.author.data,
                price=price,
                description=form.description.data,
                genre=form.genre.data   # ✅ Adicionado gênero
            )
            db.session.add(ebook)
            db.session.commit()
            flash("✅ Ebook adicionado com sucesso!", "success")
            return redirect(url_for("admin.dashboard"))
        except ValueError:
            flash("❌ Preço inválido. Use ponto ou vírgula corretamente.", "danger")
    elif request.method == "POST":
        print("❌ Erros no formulário de ebook:", form.errors)
        flash("❌ Erro ao adicionar ebook. Verifique os campos preenchidos.", "danger")
    return render_template("admin/add_ebook.html", form=form)

# ✏️ Editar Livro
@admin.route("/edit_book/<int:book_id>", methods=["GET", "POST"])
@login_required
@admin_required
def edit_book(book_id):
    book = Book.query.get_or_404(book_id)
    form = BookForm(obj=book)
    if form.validate_on_submit():
        book.title = form.title.data
        book.author = form.author.data
        book.price = float(str(form.price.data).replace(",", "."))
        book.description = form.description.data
        book.genre = form.genre.data
        db.session.commit()
        flash("✅ Livro atualizado com sucesso!", "success")
        return redirect(url_for("admin.dashboard"))
    return render_template("admin/edit_book.html", form=form, book=book)

# 🗑️ Excluir Livro
@admin.route("/delete_book/<int:book_id>", methods=["POST"])
@login_required
@admin_required
def delete_book(book_id):
    book = Book.query.get_or_404(book_id)
    db.session.delete(book)
    db.session.commit()
    flash("✅ Livro excluído com sucesso!", "success")
    return redirect(url_for("admin.dashboard"))

# ✏️ Editar Ebook
@admin.route("/edit_ebook/<int:ebook_id>", methods=["GET", "POST"])
@login_required
@admin_required
def edit_ebook(ebook_id):
    ebook = Ebook.query.get_or_404(ebook_id)
    form = EbookForm(obj=ebook)
    if form.validate_on_submit():
        ebook.title = form.title.data
        ebook.author = form.author.data
        ebook.price = float(str(form.price.data).replace(",", "."))
        ebook.description = form.description.data
        ebook.genre = form.genre.data
        db.session.commit()
        flash("✅ Ebook atualizado com sucesso!", "success")
        return redirect(url_for("admin.dashboard"))
    return render_template("admin/edit_ebook.html", form=form, ebook=ebook)

# 🗑️ Excluir Ebook
@admin.route("/delete_ebook/<int:ebook_id>", methods=["POST"])
@login_required
@admin_required
def delete_ebook(ebook_id):
    ebook = Ebook.query.get_or_404(ebook_id)
    db.session.delete(ebook)
    db.session.commit()
    flash("✅ Ebook excluído com sucesso!", "success")
    return redirect(url_for("admin.dashboard"))
