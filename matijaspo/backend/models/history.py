from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database import Base


class History(Base):

    __tablename__ = "history"

    id = Column(Integer, primary_key=True)

    username = Column(String)

    song = Column(String)