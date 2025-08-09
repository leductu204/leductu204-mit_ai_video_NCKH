"""
Database models for the application
"""
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean
from sqlalchemy.sql import func
from app.database import Base

class User(Base):
    """User model for storing user information and credits"""
    __tablename__ = "users"
    
    id = Column(String, primary_key=True, index=True)  # OAuth user ID
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    role = Column(String, default="user")  # user, admin
    credits = Column(Integer, default=100)
    picture = Column(String, nullable=True)
    auth_provider = Column(String, default="google")  # google, github, etc.
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    last_login = Column(DateTime(timezone=True), server_default=func.now())
    is_active = Column(Boolean, default=True)

class CreditPricing(Base):
    """Credit pricing tiers model"""
    __tablename__ = "credit_pricing"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    from_chars = Column(Integer, nullable=False)
    to_chars = Column(Integer, nullable=False)
    cost_credits = Column(Integer, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

class VideoTask(Base):
    """Model to track video generation tasks (optional for analytics)"""
    __tablename__ = "video_tasks"
    
    id = Column(String, primary_key=True)  # task_id
    user_id = Column(String, nullable=False, index=True)
    script_length = Column(Integer, nullable=False)
    credits_used = Column(Integer, nullable=False)
    task_type = Column(String, nullable=False)  # video, audio, subtitle
    status = Column(String, default="pending")  # pending, completed, failed
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
