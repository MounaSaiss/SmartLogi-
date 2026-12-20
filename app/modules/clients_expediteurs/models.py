
from sqlalchemy import Column, Integer, String
from app.core.base import Base


class ClientExpediteur(Base):
    __tablename__ = "clients_expediteurs"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(100), nullable=False)
    prenom = Column(String(100), nullable=False)
    telephone = Column(String(20), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    adresse = Column(String(255), nullable=False)
