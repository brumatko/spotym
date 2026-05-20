from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database import Base


class Song(Base):

    __tablename__ = "songs"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    title = Column(String)

    artist = Column(String)

    filename = Column(String)

    cover = Column(String)

    duration = Column(String)