from fastapi import APIRouter, HTTPException , status
from app.models.Myanmarstaging import Myanmarstaging
from sqlmodel import Session, select

router = APIRouter(prefix="/Myanmarstaging", tags=["Myanmarstaging"])
from ..database import engine

@router.get("/", summary="Get all Myanmarstaging")
async def get_all():
    with Session(engine) as session:
        statement = select(Myanmarstaging)
        results = session.exec(statement).all()
        return results



@router.post("/", summary="Create a new Myanmarstaging", status_code=status.HTTP_201_CREATED)
async def create_item(_Myanmarstaging : Myanmarstaging):
    with Session(engine) as session:
        session.add(_Myanmarstaging)
        session.commit()
        session.refresh(_Myanmarstaging)
        return _Myanmarstaging


@router.get("/{item_id}", summary="Get Myanmarstaging by ID")
async def get_item(item_id: int):
    with Session(engine) as session:
        item = session.get(Myanmarstaging, item_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Myanmarstaging not found")
        return item



@router.put("/{item_id}", summary="Update Myanmarstaging")
async def update_item(_Myanmarstaging : Myanmarstaging , item_id: int):
    with Session(engine) as session:

        item = session.get(Myanmarstaging, item_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Myanmarstaging not found")

        for key, value in _Myanmarstaging.model_dump(exclude_unset=True).items():
            setattr(item, key, value)

        session.add(item)
        session.commit()
        session.refresh(item)
        return item


@router.delete("/{item_id}", summary="Delete Myanmarstaging" ,status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(item_id: int):

    with Session(engine) as session:
        item = session.get(Myanmarstaging, item_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Myanmarstaging not found")

        session.delete(item)
        session.commit()
        return None
