from pydantic import BaseModel, ConfigDict

class AtletaBase(BaseModel):
    nome: str
    centro_treinamento: str
    categoria: str

class AtletaCreate(AtletaBase):
    cpf: str

class AtletaResponse(AtletaBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
