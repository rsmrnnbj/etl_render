from sqlmodel import Field, SQLModel


class Myanmarstaging(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
