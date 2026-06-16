from pydantic import BaseModel


class SelecaoBase(BaseModel):
    nome: str
    pais: str
    grupo: str
    confederacao: str
    treinador: str
    fase_atual: str = "Grupos"


class SelecaoCreate(SelecaoBase):
    pass


class SelecaoUpdate(SelecaoBase):
    pass


class SelecaoResponse(SelecaoBase):
    id: int

    model_config = {"from_attributes": True}
