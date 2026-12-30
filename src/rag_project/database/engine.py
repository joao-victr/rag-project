from sqlalchemy import (
    text,
    create_engine, 
    MetaData,
    Table,
    Column,
    Integer,
    String
    )
from sqlalchemy.orm import Session

engine = create_engine("postgresql+psycopg://postgres:minhasenha@localhost:5432/rag-project")

metadata_obj = MetaData()

user_table = Table(
    "user_account",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("name", String(30)),
    Column("fullname", String)
)