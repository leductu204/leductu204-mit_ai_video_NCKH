"""
Database service layer for user and credit operations
"""
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.models.database_models import User, CreditPricing, VideoTask
from app.database import get_db
from datetime import datetime

class UserService:
    """Service class for user operations"""
    
    @staticmethod
    def get_user_by_id(db: Session, user_id: str) -> Optional[User]:
        """Get user by ID"""
        return db.query(User).filter(User.id == user_id).first()
    
    @staticmethod
    def get_user_by_email(db: Session, email: str) -> Optional[User]:
        """Get user by email"""
        return db.query(User).filter(User.email == email).first()
    
    @staticmethod
    def create_user(db: Session, user_data: dict) -> User:
        """Create a new user"""
        user = User(**user_data)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    
    @staticmethod
    def update_user(db: Session, user_id: str, user_data: dict) -> Optional[User]:
        """Update user data"""
        user = db.query(User).filter(User.id == user_id).first()
        if user:
            for key, value in user_data.items():
                if hasattr(user, key):
                    setattr(user, key, value)
            user.last_login = datetime.utcnow()
            db.commit()
            db.refresh(user)
        return user
    
    @staticmethod
    def update_user_credits(db: Session, user_id: str, credits: int) -> Optional[User]:
        """Update user credits"""
        user = db.query(User).filter(User.id == user_id).first()
        if user:
            user.credits = credits
            db.commit()
            db.refresh(user)
        return user
    
    @staticmethod
    def deduct_credits(db: Session, user_id: str, amount: int) -> bool:
        """Deduct credits from user account"""
        user = db.query(User).filter(User.id == user_id).first()
        if user and user.credits >= amount:
            user.credits -= amount
            db.commit()
            return True
        return False
    
    @staticmethod
    def add_credits(db: Session, user_id: str, amount: int) -> Optional[User]:
        """Add credits to user account"""
        user = db.query(User).filter(User.id == user_id).first()
        if user:
            user.credits += amount
            db.commit()
            db.refresh(user)
        return user
    
    @staticmethod
    def get_all_users(db: Session, skip: int = 0, limit: int = 100) -> List[User]:
        """Get all users with pagination"""
        return db.query(User).offset(skip).limit(limit).all()

class CreditPricingService:
    """Service class for credit pricing operations"""
    
    @staticmethod
    def get_all_pricing_tiers(db: Session) -> List[CreditPricing]:
        """Get all pricing tiers ordered by from_chars"""
        return db.query(CreditPricing).order_by(CreditPricing.from_chars).all()
    
    @staticmethod
    def get_credit_cost_for_chars(db: Session, char_count: int) -> int:
        """Get credit cost for a given character count"""
        pricing = db.query(CreditPricing).filter(
            CreditPricing.from_chars <= char_count,
            CreditPricing.to_chars >= char_count
        ).first()
        
        if pricing:
            return pricing.cost_credits
        
        # Fallback: find the highest tier if char_count exceeds all ranges
        highest_tier = db.query(CreditPricing).order_by(desc(CreditPricing.to_chars)).first()
        return highest_tier.cost_credits if highest_tier else 100
    
    @staticmethod
    def create_pricing_tier(db: Session, pricing_data: dict) -> CreditPricing:
        """Create a new pricing tier"""
        pricing = CreditPricing(**pricing_data)
        db.add(pricing)
        db.commit()
        db.refresh(pricing)
        return pricing
    
    @staticmethod
    def update_pricing_tier(db: Session, tier_id: int, pricing_data: dict) -> Optional[CreditPricing]:
        """Update a pricing tier"""
        pricing = db.query(CreditPricing).filter(CreditPricing.id == tier_id).first()
        if pricing:
            for key, value in pricing_data.items():
                if hasattr(pricing, key):
                    setattr(pricing, key, value)
            pricing.updated_at = datetime.utcnow()
            db.commit()
            db.refresh(pricing)
        return pricing
    
    @staticmethod
    def delete_pricing_tier(db: Session, tier_id: int) -> bool:
        """Delete a pricing tier"""
        pricing = db.query(CreditPricing).filter(CreditPricing.id == tier_id).first()
        if pricing:
            db.delete(pricing)
            db.commit()
            return True
        return False
    
    @staticmethod
    def update_all_pricing_tiers(db: Session, pricing_tiers: List[dict]) -> List[CreditPricing]:
        """Replace all pricing tiers with new ones"""
        # Delete existing tiers
        db.query(CreditPricing).delete()
        
        # Create new tiers
        new_tiers = [CreditPricing(**tier_data) for tier_data in pricing_tiers]
        db.bulk_save_objects(new_tiers)
        db.commit()
        
        # Return updated tiers
        return db.query(CreditPricing).order_by(CreditPricing.from_chars).all()

class VideoTaskService:
    """Service class for video task tracking"""
    
    @staticmethod
    def create_task(db: Session, task_data: dict) -> VideoTask:
        """Create a new video task record"""
        task = VideoTask(**task_data)
        db.add(task)
        db.commit()
        db.refresh(task)
        return task
    
    @staticmethod
    def update_task_status(db: Session, task_id: str, status: str) -> Optional[VideoTask]:
        """Update task status"""
        task = db.query(VideoTask).filter(VideoTask.id == task_id).first()
        if task:
            task.status = status
            if status == "completed":
                task.completed_at = datetime.utcnow()
            db.commit()
            db.refresh(task)
        return task
    
    @staticmethod
    def get_user_tasks(db: Session, user_id: str, skip: int = 0, limit: int = 50) -> List[VideoTask]:
        """Get user's video tasks"""
        return db.query(VideoTask).filter(VideoTask.user_id == user_id).order_by(desc(VideoTask.created_at)).offset(skip).limit(limit).all()
