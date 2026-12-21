from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.core.base import Base


class HistoriqueStatut(Base):

    __tablename__ = "historique_statuts"

    id = Column(Integer, primary_key=True, index=True)
    colis_id = Column(
        Integer,
        ForeignKey("colis.id"),
        nullable=False
    )
    ancien_statut = Column(String(30), nullable=False)
    nouveau_statut = Column(String(30), nullable=False)
    commentaire = Column(String(255), nullable=True)
    date_changement = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )