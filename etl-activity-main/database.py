from sqlmodel import SQLModel, create_engine

DB_URL = "postgresql://db_nako_sx2g_user:yq924TABUGSgVewCGPP5RwAMVYjplgSq@dpg-d8199augvqtc73e6oe6g-a.singapore-postgres.render.com/db_nako_sx2g"

engine = create_engine(DB_URL)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
