from datetime import UTC, datetime
from typing import override

import sqlalchemy as sa
import sqlalchemy.orm as so
from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash

from app import db, login


class User(UserMixin, db.Model):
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

    def set_password(self, password: str):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str):
        return check_password_hash(self.password_hash, password)  # pyright: ignore[reportArgumentType]


@login.user_loader  # pyright: ignore[reportUnknownMemberType]
def load_user(id: int):
    return db.session.get(User, int(id))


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

    @override
    def __repr__(self):
        return f"<TodoItem {self.id}>"
