from sqlalchemy import Column, Integer, String, Boolean, JSON
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(100), nullable=False)
    prenom = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)

    # Onboarding / centres d'intérêt
    interests = Column(JSON, nullable=True)  # ["sport", "musique", ...]
    onboarding_done = Column(Boolean, default=False)
