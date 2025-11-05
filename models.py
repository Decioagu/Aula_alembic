from sqlalchemy import Column, Integer, String, create_engine, text
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    nome = Column(String(50), nullable=False)
    idade = Column(Integer)  # nova coluna adicionada!

# Banco SQLite local
engine = create_engine("mysql+pymysql://root:Enigma.1@localhost:3306/banco_alembic", echo=True)

with engine.connect() as conn:
    print("Conectado com sucesso!")

with engine.connect() as conn:
    print("Conectado com sucesso!")
    resultado = conn.execute(text("SHOW COLUMNS FROM usuarios"))
    for linha in resultado:
        print(linha)