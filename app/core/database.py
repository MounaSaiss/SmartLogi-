#Préparation de Connexion  entre FastAPI et PostgreSQL avec SQLAIchemy 


from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.core.config import settings
from app.core.base import Base

#Création du moteur SQLAlchemy
engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
    pool_pre_ping=True
)
#engine = Gestion de conexion entre python et postgresql

#Création de la fabrique de sessions
SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)
#SESSIONLOCAL = Fabrique de sessions pour interagir avec la base de données

#Dépendance pour obtenir une session DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
#get_db = Fournit une session à une route FastAPI et la ferme après utilisation.