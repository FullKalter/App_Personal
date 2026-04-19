from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from . import models, schemas
from .database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Sessão do banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"mensagem": "API funcionando!"}


# Criar aluno
@app.post("/alunos")
def criar_aluno(aluno: schemas.AlunoCreate, db: Session = Depends(get_db)):
    novo_aluno = models.Aluno(
        nome=aluno.nome,
        email=aluno.email,
        senha=aluno.senha
    )

    db.add(novo_aluno)
    db.commit()
    db.refresh(novo_aluno)

    return novo_aluno

# Login aluno
@app.post("/login")
def login(aluno: schemas.AlunoLogin, db: Session = Depends(get_db)):
    aluno_db = db.query(models.Aluno).filter(
        models.Aluno.email ==aluno.email,
        models.Aluno.senha == aluno.senha
    ).first()

    if not aluno_db:
        return {"erro": "Email ou senha inválidos"}
    
    return aluno_db

# Burcar aluno por ID
@app.get("/alunios/{alono_id}")
def buscar_aluno(aluno_id: int, db: Session = Depends(get_db)):
    aluno = db.query(models.Aluno).filter(models.Aluno.id == aluno_id).first()

    if not aluno:
        return {"erro": "Aluno não encontrado"}
    
    return aluno

# Salvar treinos, dietas e horários 
@app.post("/treinos")
def criar_treino(treino: schemas.TreinoCreate, db: Session = Depends(get_db)):
    novo_treino = models.Treino(
        descricao=treino.descricao,
        aluno_id=treino.aluno_id
    )

    db.add(novo_treino)
    db.commit()
    db.refresh(novo_treino)

    return novo_treino
@app.post("/dietas")
def criar_dieta(dieta: schemas.DietaCreate, db: Session = Depends(get_db)):
    nova_dieta = models.Dieta(
        descricao=dieta.descricao,
        aluno_id=dieta.aluno_id
    )

    db.add(nova_dieta)
    db.commit()
    db.refresh(nova_dieta)

    return nova_dieta
@app.post("/horarios")
def criar_horario(horario: schemas.HorarioCreate, db: Session = Depends(get_db)):
    novo_horario = models.Horario(
        horario=horario.horario,
        aluno_id=horario.aluno_id
    )

    db.add(novo_horario)
    db.commit()
    db.refresh(novo_horario)

    return novo_horario

#Buscar treinos, dietas e horários
@app.get("/alunos/{aluno_id}/treinos")
def listar_treinos(aluno_id: int, db: Session = Depends(get_db)):
    treinos = db.query(models.Treino).filter(
        models.Treino.aluno_id == aluno_id
    ).all()

    return treinos
@app.get("/alunos/{aluno_id}/dietas")
def listar_dietas(aluno_id: int, db: Session = Depends(get_db)):
    dietas = db.query(models.Dieta).filter(
        models.Dieta.aluno_id == aluno_id
    ).all()

    return dietas
@app.get("/alunos/{aluno_id}/horarios")
def listar_horarios(aluno_id: int, db: Session = Depends(get_db)):
    horarios = db.query(models.Horario).filter(
        models.Horario.aluno_id == aluno_id
    ).all()

    return horarios