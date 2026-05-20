from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database import Base


class RecentlyPlayed(Base):

    __tablename__ = "recently_played"

    id = Column(Integer, primary_key=True)

    username = Column(String)

    song_id = Column(Integer)