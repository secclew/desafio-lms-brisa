import os

class Config:
    SECRET_KEY = 'minha_chave_secreta'  # Troque por uma chave aleatória
    SQLALCHEMY_DATABASE_URI = 'sqlite:///livraria.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
