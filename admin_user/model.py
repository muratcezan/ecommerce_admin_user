# ecommerce_admin_user/model.py

import uuid
from datetime import datetime
from shared_db import db

class Admin(db.Model):
    __tablename__ = "admins"

    # UUID string olarak primary key
    id = db.Column(
        db.String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4()),
        unique=True,
        nullable=False
    )

    username      = db.Column(db.String(80), unique=True, nullable=False)
    email         = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.Text, nullable=False)
    created_at    = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at    = db.Column(
                       db.DateTime,
                       nullable=False,
                       default=datetime.utcnow,
                       onupdate=datetime.utcnow
                   )

    def __repr__(self):
        return f"<Admin {self.username!r}>"
