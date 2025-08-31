# Desafio Livraria

Aplicativo web inicial para gerenciamento de biblioteca de ebooks e livros físicos.  
Parte do desafio de desenvolvimento de sistemas, com foco em **Flask**, **Python** e **Bootstrap**.

---

## Tecnologias e bibliotecas utilizadas

- **Python 3.13.7** – linguagem principal  
- **Flask** – microframework web  
- **Flask-Login** – autenticação e gerenciamento de usuários  
- **Flask-WTF** – formulários e validação  
- **Flask-SQLAlchemy** – ORM para banco de dados SQLite  
- **Bootstrap 5** – framework CSS para front-end responsivo  
- **Jinja2** – template engine para renderizar HTML dinamicamente  

---

## Estrutura do projeto


DesafioLivraria/
│
├── app/ # Código principal do aplicativo Flask
│ ├── init.py # Criação da app e inicialização das extensões
│ ├── models.py # Modelos do banco de dados (User, Book, Ebook, Purchase)
│ ├── routes/ # Rotas organizadas por blueprint
│ │ ├── main.py # Rotas públicas e da biblioteca
│ │ ├── auth.py # Rotas de autenticação
│ │ └── admin.py # Rotas administrativas
│ ├── templates/ # Templates Jinja2
│ │ ├── base.html # Template base
│ │ ├── my_library.html # Tela da biblioteca do usuário
│ │ └── ... # Outros templates
│ └── static/ # Arquivos estáticos (CSS, imagens, JS)
│
├── requirements.txt # Dependências Python
├── run.py # Arquivo principal para iniciar a aplicação
└── README.md # Este arquivo


---

## Funcionalidades implementadas

- **Cadastro e login de usuários**  
- **Biblioteca pessoal do usuário**, com ebooks e livros físicos listados em cards  
- **Download fictício de ebooks**, com mensagens de feedback via Flash  
- **Layout responsivo** com Bootstrap 5  
- **Validação de formulários** e proteção CSRF com Flask-WTF  
- **Gerenciamento de dados** com Flask-SQLAlchemy (SQLite)  

---

## Credenciais de administrador

Para acessar o painel administrativo:

- **Username:** Eduardo  
- **Email:** eduardo@example.com  
- **Senha:** senha_segura123  

> ⚠️ Essas credenciais são apenas para teste em ambiente local.

---

## Como rodar o projeto

1. Clonar o repositório:

```bash
git clone https://github.com/seu_usuario/desafio-livraria.git
cd desafio-livraria

python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

pip install -r requirements.txt
flask run

O app estará disponível em http://127.0.0.1:5000.

Próximos aprimoramentos

Integração com sistema de pagamento real

Upload de capas para livros e ebooks

Dashboard administrativo completo

Filtros e categorias na biblioteca

