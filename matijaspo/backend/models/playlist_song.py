from sqlalchemy import Column
from sqlalchemy import Integer

from database import Base


class PlaylistSong(Base):

    __tablename__ = "playlist_songs"

    id = Column(Integer, primary_key=True, index=True)

    playlist_id = Column(Integer)

    song_id = Column(Integer)