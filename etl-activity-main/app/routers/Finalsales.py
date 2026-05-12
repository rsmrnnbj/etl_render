from fastapi import APIRouter, HTTPException , status
from app.models.Finalsales import Finalsales
from sqlmodel import Session, select

router = APIRouter(prefix="/Finalsales", tags=["Finalsales"])
from ..database import engine

@router.get("/", summary="Get all Finalsales")
async def get_all():
    with Session(engine) as session:
        statement = select(Finalsales)
        results = session.exec(statement).all()
        return results



@router.post("/", summary="Create a new Finalsales", status_code=status.HTTP_201_CREATED)
async def create_item(_Finalsales : Finalsales):
    with Session(engine) as session:
        session.add(_Finalsales)
        session.commit()
        session.refresh(_Finalsales)
        return _Finalsales


@router.get("/{item_id}", summary="Get Finalsales by ID")
async def get_item(item_id: int):
    with Session(engine) as session:
        item = session.get(Finalsales, item_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Finalsales not found")
        return item



@router.put("/{item_id}", summary="Update Finalsales")
async def update_item(_Finalsales : Finalsales , item_id: int):
    with Session(engine) as session:

        item = session.get(Finalsales, item_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Finalsales not found")

        for key, value in _Finalsales.model_dump(exclude_unset=True).items():
            setattr(item, key, value)

        session.add(item)
        session.commit()
        session.refresh(item)
        return item


@router.delete("/{item_id}", summary="Delete Finalsales" ,status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(item_id: int):

    with Session(engine) as session:
        item = session.get(Finalsales, item_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Finalsales not found")

        session.delete(item)
        session.commit()
        return None
