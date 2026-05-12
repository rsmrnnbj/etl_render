from sqlmodel import Field, SQLModel


class Japanstaging(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
