from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Aluno(Base):
    __tablename__ = "alunos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String)
    email = Column(String)
    senha = Column(String)

    treinos = relationship("Treino", back_populates="aluno")
    dietas = relationship("Dieta", back_populates="aluno")
    horarios = relationship("Horario", back_populates="aluno")


class Treino(Base):
    __tablename__ = "treinos"

    id = Column(Integer, primary_key=True, index=True)
    descricao = Column(String)
    aluno_id = Column(Integer, ForeignKey("alunos.id"))

    aluno = relationship("Aluno", back_populates="treinos")


class Dieta(Base):
    __tablename__ = "dietas"

    id = Column(Integer, primary_key=True, index=True)
    descricao = Column(String)
    aluno_id = Column(Integer, ForeignKey("alunos.id"))

    aluno = relationship("Aluno", back_populates="dietas")


class Horario(Base):
    __tablename__ = "horarios"

    id = Column(Integer, primary_key=True, index=True)
    horario = Column(String)
    aluno_id = Column(Integer, ForeignKey("alunos.id"))

    aluno = relationship("Aluno", back_populates="horarios")