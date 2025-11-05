# Aula_alembic
Sistema de migrações banco de dados

Alembic é uma ferramenta de migração de banco de dados usada junto com o SQLAlchemy (a biblioteca ORM mais popular do Python). Quando você cria ou altera seus modelos (models.py) no SQLAlchemy, o Alembic serve para sincronizar essas mudanças com o banco de dados — criando, modificando ou removendo tabelas e colunas automaticamente.

Alembic = “controle de versão” para seu banco de dados, assim como o Git é para o seu código.

### Comandos principais:
````
alembic init alembic	→  Inicializa o sistema de migrações
alembic revision --autogenerate -m "mensagem"	→  Gera uma nova migração automaticamente
alembic upgrade head	→  Aplica todas as migrações pendentes
alembic downgrade -1	→  Desfaz a última migração
````
---
---
---

### Quando você não usa Alembic

Quando você mesmo cria as "tabelas" no banco e faz alterações, exemplo:

````
from sqlalchemy import create_engine
from workout_api.db import Base

engine = create_engine("mysql+pymysql://root:Enigma.1@localhost:3306/banco_alembic", echo=True) # Cria o banco
Base.metadata.create_all(bind=engine) # Cria as "tabelas"
...
````

OU

````
CREATE TABLE pessoa (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL
);
````

![alt text](IMAGENS/analogia.png)
---

### Quando você usa Alembic

O Alembic gera um arquivo de migração contendo as instruções SQL necessárias.

Você aplica essas migrações com "alembic upgrade head".
- Ele é útil quando:
    - O banco já tem dados reais (você não pode simplesmente apagar tudo).
    - O projeto está em produção.
    - Múltiplas pessoas estão mexendo no código e banco.
    - Você quer versionar as alterações de estrutura do banco junto com o código.

---
---
---

Estrutura do projeto
````
projeto_alembic/
│
├── main.py
├── models.py
├── alembic.ini
└── alembic/
    ├── env.py
    ├── script.py.mako
    └── versions/
````
---

### Criar o projeto e instalar dependências
````
python -m venv venv
venv\Scripts\activate
pip install sqlalchemy alembic
pip install -U sqlalchemy
pip install pymysql
pip install mysqlclient
````
---

### Criar o modelo SQLAlchemy (models.py)
````
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    nome = Column(String(50), nullable=False)

# Banco SQLite local
engine = create_engine("mysql+pymysql://root:Enigma.1@localhost:3306/banco_alembic", echo=True)

````
---

### Inicializar o Alembic (alembic.ini e pasta alembic/)
````
alembic init alembic
````
- Isso cria a estrutura padrão: 
    - Um arquivo na raiz do projeto chamado **alembic.ini**
    - Uma pasta chamada alembic/
        - Essa pasta contém os arquivos internos do sistema de migração.
````
alembic/
├── env.py              ← conecta o Alembic ao seu modelo SQLAlchemy
├── script.py.mako      ← modelo usado para gerar novos arquivos de migração
└── versions/           ← onde ficam as migrations geradas (uma por versão)
````
---

### Configurar o banco no Alembic
Apos a criação do arquivo **alembic.ini**, abra o mesmo:

- Procure a seguinte linha:
````
sqlalchemy.url = driver://user:pass@localhost/dbname
````
- E altere para:
````
sqlalchemy.url = mysql+pymysql://root:Enigma.1@localhost:3306/banco_alembic
````
---

Agora abra **alembic/env.py**:
- Procure a seguinte linha:
````
target_metadata = None
````
- E altere para:
````
from models import Base
target_metadata = Base.metadata
````
---
### Criar o banco de dados MySQL (MySQL workbench)
````
CREATE DATABASE banco_alembic;
````
---

### Criar a primeira migração (arquivo de nome aleatório na pasta alembic/versions/)
- Execute:
````
alembic revision --autogenerate -m "cria tabela usuarios"
````
Isso vai gerar um arquivo de nome aleatório na pasta **alembic/versions/**, com base ao class Usuario(Base) do arquivo **models.py**

- Teixo do código **models.py**:
````
class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    nome = Column(String(50), nullable=False)
````
- Teixo do código na pasta **alembic/versions/**:
````
def upgrade() -> None:
    op.create_table(
        'usuarios',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('nome', sa.String(length=50), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
````
---

### Aplicar a migração ao banco (cria o banco e a tabela)
Isso vai criar o banco **meubanco.db** e a tabela **usuarios**
````
alembic upgrade head
````

### Inserir dados manualmente (dados.py)
- Crie e execute o arquivo **dados.py**, para inserir um usuário no banco:
````
from models import engine, Usuario
from sqlalchemy.orm import Session

with Session(engine) as session:
    user = Usuario(nome="João")
    session.add(user)
    session.commit()

print("Usuário inserido!")
````

### Conferir o resultado do banco de dados (conferir.py)
````
from models import engine
from sqlalchemy import text

with engine.connect() as conn:
    resultado = conn.execute(text("PRAGMA table_info(usuarios)"))
    for linha in resultado:
        print(linha)
````

---
---
---


# Extra atualização do banco de dados (models.py)

### Alterar o modelo (models.py)
- Adicionar uma nova coluna
````
class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    nome = Column(String(50), nullable=False)
    idade = Column(Integer)  # nova coluna adicionada!
````

### Gerar nova migração (novo arquivo de nome aleatório na pasta alembic/versions/)
```
alembic revision --autogenerate -m "adiciona coluna idade em usuarios"
```

O Alembic detecta a diferença e gera:
````
def upgrade() -> None:
    op.add_column('usuarios', sa.Column('idade', sa.Integer(), nullable=True))

def downgrade() -> None:
    op.drop_column('usuarios', 'idade')
````
---

### Aplicar a nova migração 
- Atualização da tabela **usuarios** com **idade** e sem apagar os dados antigos.
````
alembic upgrade head
````

### Conferir o resultado do banco de dados (conferir.py)
````
from models import engine
from sqlalchemy import text

with engine.connect() as conn:
    resultado = conn.execute(text("PRAGMA table_info(usuarios)"))
    for linha in resultado:
        print(linha)
````

![alt text](IMAGENS/resumo.png)
