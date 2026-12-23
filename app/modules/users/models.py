
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from app.modules.livreurs.models import Livreur
from app.modules.clients_expediteurs.models import ClientExpediteur
from sqlalchemy.sql import func
from app.core.base import Base


class RoleUtilisateur:
    GESTIONNAIRE = "GESTIONNAIRE"
    LIVREUR = "LIVREUR"
    CLIENT = "CLIENT"


class Utilisateur(Base):
    __tablename__ = "utilisateurs"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(String(255), unique=True, nullable=False, index=True)

    mot_de_passe_hash = Column(String(255), nullable=False)

    role = Column(String(30), nullable=False)

    livreur_id = Column(
        Integer,
        ForeignKey("livreurs.id"),
        nullable=True,
        unique=True
    )

    client_expediteur_id = Column(
        Integer,
        ForeignKey("clients_expediteurs.id"),
        nullable=True,
        unique=True
    )

    date_creation = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
