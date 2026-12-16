from sqlalchemy import Column, Integer, String
from app.core.base import Base



class Zone(Base):
    __tablename__ = "zones"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String , nullable=False)
    code_postal = Column(String ,  unique=True, nullable=False)