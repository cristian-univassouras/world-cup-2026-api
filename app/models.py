from sqlalchemy import Column, Integer, String
from app.database import Base


class Selecao(Base):
    __tablename__ = "selecoes"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), unique=True, nullable=False)
    pais = Column(String(100), nullable=False)
    grupo = Column(String(2), nullable=False)
    confederacao = Column(String(20), nullable=False)
    treinador = Column(String(100), nullable=False)
    fase_atual = Column(String(20), nullable=False, default="Grupos")
