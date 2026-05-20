from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database import Base


class Playlist(Base):

    __tablename__ = "playlists"

    id = Column(Integer, primary_key=True)

    name = Column(String)

    owner = Column(String)