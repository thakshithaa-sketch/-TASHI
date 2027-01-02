from datetime import datetime

from sqlalchemy import Boolean, DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class User(Base):
    __tablename__ = "users"

    # Unique identifier for each user.
    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    # User's display name.
    display_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    # Configurable timezone for scheduling and date calculations.
    timezone_name: Mapped[str] = mapped_column(
        String(64),
        nullable=False,
        default="UTC",
    )

    # Whether this user account is active.
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )

    # Automatically records when the user was created.
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
    )

    # Automatically updates when the user record changes.
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
    )