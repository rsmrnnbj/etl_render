from fastapi import APIRouter, HTTPException , status
from app.models.Japanstaging import Japanstaging
from sqlmodel import Session, select

router = APIRouter(prefix="/Japanstaging", tags=["Japanstaging"])
from ..database import engine

@router.get("/", summary="Get all Japanstaging")
async def get_all():
    with Session(engine) as session:
        statement = select(Japanstaging)
        results = session.exec(statement).all()
        return results



@router.post("/", summary="Create a new Japanstaging", status_code=status.HTTP_201_CREATED)
async def create_item(_Japanstaging : Japanstaging):
    with Session(engine) as session:
        session.add(_Japanstaging)
        session.commit()
        session.refresh(_Japanstaging)
        return _Japanstaging


@router.get("/{item_id}", summary="Get Japanstaging by ID")
async def get_item(item_id: int):
    with Session(engine) as session:
        item = session.get(Japanstaging, item_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Japanstaging not found")
        return item



@router.put("/{item_id}", summary="Update Japanstaging")
async def update_item(_Japanstaging : Japanstaging , item_id: int):
    with Session(engine) as session:

        item = session.get(Japanstaging, item_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Japanstaging not found")

        for key, value in _Japanstaging.model_dump(exclude_unset=True).items():
            setattr(item, key, value)

        session.add(item)
        session.commit()
        session.refresh(item)
        return item


@router.delete("/{item_id}", summary="Delete Japanstaging" ,status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(item_id: int):

    with Session(engine) as session:
        item = session.get(Japanstaging, item_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Japanstaging not found")

        session.delete(item)
        session.commit()
        return None
