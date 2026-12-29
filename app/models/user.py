import uuid
from datetime import datetime
from sqlalchemy import String,Boolean,DateTime,func,text
from sqlalchemy.dialects.postgresql import uuid
from sqlalchemy.orm import Mapped,mapped_column
from app.database.base import Base
class User(Base):
    __tablename__="users"
    id:Mapped[uuid.UUID]=mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    email:Mapped[str]=mapped_column(
        String(255),
        unique=True,
        nullable=False
    )
    hashed_password:Mapped[str]=mapped_column(
        String(255),
        nullable=False
    )
    display_name:Mapped[str | None]=mapped_column(
        String(100),
        nullable=True
    )is_active:Mapped[bool]=mapped_column(
        Boolean,
        default=True,
        server_default=text("true"),
        nullable=False
    )
    created_at:Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=false
    )
    updated_at:Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )