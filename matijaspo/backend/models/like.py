from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database import Base


class Like(Base):

    __tablename__ = "likes"

    id = Column(Integer, primary_key=True)

    username = Column(String)

    song_id = Column(Integer)