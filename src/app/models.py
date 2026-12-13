from datetime import datetime, timezone, UTC
from typing import override

import sqlalchemy as sa
import sqlalchemy.orm as so

from app import db


class User(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    username: so.Mapped[str] = so.mapped_column(sa.String(64), index=True, unique=True)
    email: so.Mapped[str] = so.mapped_column(sa.String(120), index=True, unique=True)
    password_hash: so.Mapped[str | None] = so.mapped_column(sa.String(256))

    items_created: so.WriteOnlyMapped[TodoItem] = so.relationship(
        back_populates="created_by"
    )

    @override
    def __repr__(self):
        return f"<User {self.username}>"


class TodoItem(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    title: so.Mapped[str] = so.mapped_column(sa.String(128))
    created_timestamp: so.Mapped[datetime] = so.mapped_column(
        index=True, default=lambda: datetime.now(UTC)
    )
    completed: so.Mapped[bool] = so.mapped_column(
        sa.Boolean, unique=False, default=False
    )
    user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id), index=True)
    created_by: so.Mapped[User] = so.relationship(back_populates="items_created")
