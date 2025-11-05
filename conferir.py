from models import engine
from sqlalchemy import text

with engine.connect() as conn:
    resultado = conn.execute(text("SELECT * FROM usuarios"))

    for linha in resultado:
        print(linha)
