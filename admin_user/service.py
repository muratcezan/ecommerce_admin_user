import uuid
from sqlalchemy.exc import IntegrityError, NoResultFound
from werkzeug.security import generate_password_hash, check_password_hash

from .model import Admin
from shared_db import db

class AdminService:
    @staticmethod
    def create(username: str, email: str, raw_password: str) -> Admin:
        """
        Ham parolayı alıp hash’ler ve yeni Admin kaydı oluşturur.
        """
        # Kullanıcı adı veya email zaten varsa hata
        existing = Admin.query.filter(
            (Admin.username == username) | (Admin.email == email)
        ).first()
        if existing:
            raise ValueError("Bu kullanıcı adı veya e-posta zaten kullanılıyor.")

        password_hash = generate_password_hash(raw_password)
        admin = Admin(username=username, email=email, password_hash=password_hash)
        db.session.add(admin)
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            raise

        return admin

    @staticmethod
    def authenticate(identifier: str, raw_password: str) -> Admin:
        """
        Kullanıcı adı veya email ile giriş yapar; parola doğrulanır.
        """
        admin = Admin.query.filter(
            (Admin.username == identifier) | (Admin.email == identifier)
        ).first()
        if not admin or not check_password_hash(admin.password_hash, raw_password):
            raise ValueError("Geçersiz kullanıcı adı/e-posta veya parola.")
        return admin

    @staticmethod
    def get_by_id(admin_id: str) -> Admin:
        """
        UUID ile Admin getirir; bulunamazsa NoResultFound.
        """
        admin = Admin.query.get(admin_id)
        if not admin:
            raise NoResultFound(f"{admin_id} id’li admin bulunamadı.")
        return admin

    @staticmethod
    def get_by_username(username: str) -> Admin:
        """
        Kullanıcı adına göre Admin getirir; bulunamazsa NoResultFound.
        """
        admin = Admin.query.filter_by(username=username).first()
        if not admin:
            raise NoResultFound(f"{username} kullanıcı adına sahip admin bulunamadı.")
        return admin

    @staticmethod
    def update(admin_id: str, **kwargs) -> Admin:
        """
        Varolan Admin kaydını günceller. 
        Username/email değişiminde benzersizlik kontrolü yapar. 
        Parola değişirse hash’ler.
        """
        admin = AdminService.get_by_id(admin_id)

        if "username" in kwargs and kwargs["username"] != admin.username:
            if Admin.query.filter_by(username=kwargs["username"]).first():
                raise ValueError("Bu kullanıcı adı zaten kullanılıyor.")
        if "email" in kwargs and kwargs["email"] != admin.email:
            if Admin.query.filter_by(email=kwargs["email"]).first():
                raise ValueError("Bu e-posta zaten kullanılıyor.")

        if "password" in kwargs:
            kwargs["password_hash"] = generate_password_hash(kwargs.pop("password"))

        for field, value in kwargs.items():
            if hasattr(admin, field):
                setattr(admin, field, value)

        db.session.commit()
        return admin

    @staticmethod
    def delete(admin_id: str) -> None:
        """
        UUID ile Admin kaydını siler.
        """
        admin = AdminService.get_by_id(admin_id)
        db.session.delete(admin)
        db.session.commit()

    @staticmethod
    def list_admins() -> list[Admin]:
        """
        Tüm Admin kayıtlarını oluşturulma tarihine göre getirir.
        """
        return Admin.query.order_by(Admin.created_at.desc()).all()
