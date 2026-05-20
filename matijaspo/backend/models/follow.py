from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database import Base


class Follow(Base):

    __tablename__ = "follows"

    id = Column(Integer, primary_key=True)

    follower = Column(String)

    following = Column(String)