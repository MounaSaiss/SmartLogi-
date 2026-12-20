
from sqlalchemy import Column, Integer, String, ForeignKey
from app.core.base import Base


class Colis(Base):
    __tablename__ = "colis"

    id = Column(Integer, primary_key=True, index=True)
    reference = Column(String(50), unique=True, nullable=False)
    description = Column(String(255), nullable=False)
    adresse_livraison = Column(String(255), nullable=False)
    priorite = Column(String(20), nullable=False, default="NORMALE")
    statut = Column(String(30), nullable=False, default="CREE")

    client_expediteur_id = Column(
        Integer, ForeignKey("clients_expediteurs.id"), nullable=False
    )
    destinataire_id = Column(
        Integer, ForeignKey("destinataires.id"), nullable=False
    )
    livreur_id = Column(Integer, ForeignKey("livreurs.id"), nullable=True)
    zone_id = Column(Integer, ForeignKey("zones.id"), nullable=False)
