from sqlalchemy.orm import Session
from app.repositories.user_repository import create_user

def register_user(db: Session, email: str, password: str):
    return create_user(db, email, password)