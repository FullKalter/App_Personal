from pydantic import BaseModel

class AlunoCreate(BaseModel):
    nome: str
    email: str
    senha: str

class AlunoLogin(BaseModel):
    email: str
    senha: str

class TreinoCreate(BaseModel):
    descricao: str
    aluno_id: int

class DietaCreate(BaseModel):
    descricao: str
    aluno_id: int

class HorarioCreate(BaseModel):
    horario: str
    aluno_id: int 