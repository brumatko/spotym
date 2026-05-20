from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database import Base


class Friend(Base):

    __tablename__ = "friends"

    id = Column(Integer, primary_key=True)

    username = Column(String)

    friend_username = Column(String)