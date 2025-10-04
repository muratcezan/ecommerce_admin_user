 """Admin User Package

This package provides the admin user models and services for ecommerce projects.
It depends on the shared_db package for database connection and SQLAlchemy setup.
"""

# Shared database bağlantısını import et
from shared_db.database import db, init_db

# Admin modellerini import et
from .model import Admin

# Admin servislerini import et
from .service import AdminService

# Paket dışarıya açtığımız elemanlar
__all__ = ["db", "init_db", "Admin", "AdminService"]
