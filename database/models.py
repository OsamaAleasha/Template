from sqlalchemy import MetaData, Table, Column, Integer, String, Text, ForeignKey, DateTime, JSON, Boolean
from datetime import datetime

metadata = MetaData()

test = Table(
    "test",
    metadata,
    Column("id", Integer, primary_key=True)
)