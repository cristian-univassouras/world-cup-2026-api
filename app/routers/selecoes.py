from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db

router = APIRouter(prefix="/selecoes", tags=["selecoes"])


@router.post("/", response_model=schemas.SelecaoResponse, status_code=status.HTTP_201_CREATED)
def criar_selecao(selecao: schemas.SelecaoCreate, db: Session = Depends(get_db)):
    existente = db.query(models.Selecao).filter(models.Selecao.nome == selecao.nome).first()
    if existente:
        raise HTTPException(status_code=400, detail="Seleção já cadastrada")
    nova = models.Selecao(**selecao.model_dump())
    db.add(nova)
    db.commit()
    db.refresh(nova)
    return nova


@router.get("/", response_model=list[schemas.SelecaoResponse])
def listar_selecoes(db: Session = Depends(get_db)):
    return db.query(models.Selecao).all()


@router.get("/{selecao_id}", response_model=schemas.SelecaoResponse)
def buscar_selecao(selecao_id: int, db: Session = Depends(get_db)):
    selecao = db.query(models.Selecao).filter(models.Selecao.id == selecao_id).first()
    if not selecao:
        raise HTTPException(status_code=404, detail="Seleção não encontrada")
    return selecao


@router.put("/{selecao_id}", response_model=schemas.SelecaoResponse)
def atualizar_selecao(selecao_id: int, dados: schemas.SelecaoUpdate, db: Session = Depends(get_db)):
    selecao = db.query(models.Selecao).filter(models.Selecao.id == selecao_id).first()
    if not selecao:
        raise HTTPException(status_code=404, detail="Seleção não encontrada")
    if dados.nome != selecao.nome:
        existente = db.query(models.Selecao).filter(models.Selecao.nome == dados.nome).first()
        if existente:
            raise HTTPException(status_code=400, detail="Seleção já cadastrada")
    for campo, valor in dados.model_dump().items():
        setattr(selecao, campo, valor)
    db.commit()
    db.refresh(selecao)
    return selecao


@router.delete("/{selecao_id}")
def deletar_selecao(selecao_id: int, db: Session = Depends(get_db)):
    selecao = db.query(models.Selecao).filter(models.Selecao.id == selecao_id).first()
    if not selecao:
        raise HTTPException(status_code=404, detail="Seleção não encontrada")
    db.delete(selecao)
    db.commit()
    return {"mensagem": "Seleção deletada com sucesso"}
