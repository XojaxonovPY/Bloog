
from sqlalchemy import Text, String, BIGINT
from sqlalchemy.orm import Mapped, mapped_column

from db import Base, db
from db.utils import CreatedModel


class User(CreatedModel):
    user_id:Mapped[int]=mapped_column(BIGINT)
    first_name:Mapped[str]=mapped_column(String,nullable=True)
    last_name:Mapped[str]=mapped_column(String,nullable=True)
    username:Mapped[str]=mapped_column(Text,nullable=True)

class Channels(CreatedModel):
    chat_id:Mapped[int]=mapped_column(BIGINT)
    link:Mapped[str]=mapped_column(String)


metadata = Base.metadata
