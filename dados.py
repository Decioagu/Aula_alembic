from models import engine, Usuario
from sqlalchemy.orm import Session

with Session(engine) as session:
    user = Usuario(nome="João")
    session.add(user)
    session.commit()

print("Usuário inserido!")
