from pydantic import BaseModel, Field
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Numeric
from sqlalchemy.sql import func
from app.core.base import Base


class Colis(Base):
    __tablename__ = "colis"

    id = Column(Integer, primary_key=True, index=True)
    reference = Column(String(50), unique=True, nullable=False)
    description = Column(String(255), nullable=False)
    poids = Column(Numeric(10, 2), nullable=False)
    adresse_livraison = Column(String(255), nullable=False)
    ville_destination = Column(String(100), nullable=False)
    priorite = Column(String(20), nullable=False, default="NORMALE")
    statut = Column(String(30), nullable=False, default="CREE")
    date_creation = Column(
    DateTime(timezone=True),
    server_default=func.now(),
    nullable=False
    )
    chemin_preuve_livraison = Column(
    String(255),
    nullable=True
    )

    client_expediteur_id = Column(
        Integer, ForeignKey("clients_expediteurs.id"), nullable=False
    )
    destinataire_id = Column(
        Integer, ForeignKey("destinataires.id"), nullable=False
    )
    livreur_id = Column(Integer, ForeignKey("livreurs.id"), nullable=True)
    zone_id = Column(Integer, ForeignKey("zones.id"), nullable=False)


class ColisAffectation(BaseModel):
    livreur_id: int = Field(gt=0)