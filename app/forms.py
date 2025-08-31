from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField, TextAreaField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError

# 🔑 Formulário de Login
class LoginForm(FlaskForm):
    username = StringField("Usuário", validators=[DataRequired()])
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Senha", validators=[DataRequired()])
    remember = BooleanField("Lembrar-me")
    submit = SubmitField("Entrar")

# 🆕 Formulário de Registro
class RegisterForm(FlaskForm):
    username = StringField("Usuário", validators=[DataRequired(), Length(min=3, max=150)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Senha", validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField("Confirmar Senha", validators=[DataRequired(), EqualTo("password")])
    submit = SubmitField("Registrar")

# 📚 Formulário de Livros
class BookForm(FlaskForm):
    title = StringField("Título", validators=[DataRequired()])
    author = StringField("Autor", validators=[DataRequired()])
    price = StringField("Preço", validators=[DataRequired()])
    description = TextAreaField("Descrição")
    genre = StringField("Gênero")  # sem acento no nome interno, usado como argumento
    submit = SubmitField("Salvar Livro")

    def validate_price(self, field):
        try:
            float(field.data.replace(',', '.'))
        except ValueError:
            raise ValidationError("Preço inválido. Use apenas números, com '.' ou ',' como separador decimal.")

# 📖 Formulário de Ebooks
class EbookForm(FlaskForm):
    title = StringField("Título", validators=[DataRequired()])
    author = StringField("Autor", validators=[DataRequired()])
    price = StringField("Preço", validators=[DataRequired()])
    description = TextAreaField("Descrição")
    genre = StringField("Gênero")
    submit = SubmitField("Salvar Ebook")

    def validate_price(self, field):
        try:
            float(field.data.replace(',', '.'))
        except ValueError:
            raise ValidationError("Preço inválido. Use apenas números, com '.' ou ',' como separador decimal.")
