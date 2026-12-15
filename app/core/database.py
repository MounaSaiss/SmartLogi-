#Préparation de Connexion  entre FastAPI et PostgreSQL avec SQLAIchemy 

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.core.config import settings
from app.core.base import Base

#liée en python et  SQLAlchemy
engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
    pool_pre_ping=True
)
#engine = Gestion de conexion entre python et postgresql

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)
#SESSIONLOCAL = Fabrique de sessions pour interagir avec la base de données

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
#get_db = Fournit une session à une route FastAPI et la ferme après utilisation.