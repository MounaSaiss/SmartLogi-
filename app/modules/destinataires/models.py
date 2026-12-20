
from sqlalchemy import Column, Integer, String
from app.core.base import Base


class Destinataire(Base):
    __tablename__ = "destinataires"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(100), nullable=False)
    prenom = Column(String(100), nullable=False)
    telephone = Column(String(20), nullable=False)
    adresse = Column(String(255), nullable=False)
    ville = Column(String(100), nullable=False)
