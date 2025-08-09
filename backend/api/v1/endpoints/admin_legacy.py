from fastapi import APIRouter, HTTPException, Depends, status
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from app.controllers.auth_controller_db import get_current_user_from_token
from app.database import get_db
from app.services.database_service import UserService, CreditPricingService
from app.config import config
from app.services import voice
import datetime
import os

router = APIRouter(prefix="/api/admin", tags=["admin"])

# Pydantic models
class UserModel(BaseModel):
    id: str
    name: str
    email: str
    role: str
    credits: int
    picture: Optional[str] = None
    created_at: Optional[str] = None
    last_login: Optional[str] = None
    auth_provider: Optional[str] = None

class UpdateUserRequest(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None
    credits: Optional[int] = None

class AddCreditsRequest(BaseModel):
    amount: int

class DashboardStats(BaseModel):
    total_users: int
    total_videos: int
    total_credits_used: int
    active_users_today: int
    recent_activity: List[Dict[str, Any]]

class SystemSettings(BaseModel):
    site_name: str
    max_video_length: int
    default_credits: int
    maintenance_mode: bool
    hide_logs: bool
    ffmpeg_path: str
    ffmpeg_ram_limit: float
    max_concurrent_tasks: int
    hide_config: bool

class SystemStatus(BaseModel):
    status: str
    uptime: str
    memory_usage: str
    cpu_usage: str
    disk_usage: str

class APIConfiguration(BaseModel):
    llm_provider: str
    language: str
    gemini_api_key: str
    pexels_api_key: str
    pixabay_api_key: str
    base_url: str
    model_name: str

class UpdateAPIConfigRequest(BaseModel):
    llm_provider: Optional[str] = None
    language: Optional[str] = None
    gemini_api_key: Optional[str] = None
    pexels_api_key: Optional[str] = None
    pixabay_api_key: Optional[str] = None
    base_url: Optional[str] = None
    model_name: Optional[str] = None

def require_admin(current_user: dict = Depends(get_current_user_from_token)):
    """Require admin role"""
    if current_user.get('role') != 'admin':
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    return current_user

@router.get("/stats", response_model=DashboardStats)
async def get_dashboard_stats(current_user: dict = Depends(require_admin), db: Session = Depends(get_db)):
    """Get admin dashboard statistics"""
    
    # Get real data from database
    all_users = UserService.get_all_users(db)
    stats = DashboardStats(
        total_users=len(all_users),
        total_videos=42,  # TODO: Replace with real count
        total_credits_used=1500,  # TODO: Replace with real count
        active_users_today=5,  # TODO: Replace with real count
        recent_activity=[
            {
                "id": "1",
                "user": "user@example.com",
                "action": "Generated video",
                "timestamp": "2025-01-02T10:30:00Z"
            },
            {
                "id": "2", 
                "user": "admin@example.com",
                "action": "Updated settings",
                "timestamp": "2025-01-02T09:15:00Z"
            }
        ]
    )
    
    return stats

@router.get("/api-config", response_model=APIConfiguration)
async def get_api_configuration(current_user: dict = Depends(require_admin)):
    """Get the current API configuration."""
    
    # Extract first API key from list or return empty string
    pexels_keys = config.app.get("pexels_api_keys", [])
    pexels_key = pexels_keys[0] if pexels_keys and len(pexels_keys) > 0 else ""
    
    pixabay_keys = config.app.get("pixabay_api_keys", [])
    pixabay_key = pixabay_keys[0] if pixabay_keys and len(pixabay_keys) > 0 else ""
    
    config_data = APIConfiguration(
        llm_provider=config.app.get("llm_provider", "gemini"),
        language=config.ui.get("language", "en"),
        gemini_api_key=config.app.get("gemini_api_key", ""),
        pexels_api_key=pexels_key,
        pixabay_api_key=pixabay_key,
        base_url=config.app.get("gemini_base_url", "https://generativelanguage.googleapis.com"),
        model_name=config.app.get("gemini_model_name", "gemini-1.5-flash")
    )
    return config_data

@router.put("/api-config", response_model=APIConfiguration)
async def update_api_configuration(
    api_config: UpdateAPIConfigRequest,
    current_user: dict = Depends(require_admin)
):
    """Update the API configuration and save to config file."""

    if api_config.llm_provider is not None:
        config.app["llm_provider"] = api_config.llm_provider
    if api_config.language is not None:
        config.ui["language"] = api_config.language
    if api_config.gemini_api_key is not None:
        config.app["gemini_api_key"] = api_config.gemini_api_key
    if api_config.pexels_api_key is not None:
        config.app["pexels_api_keys"] = [api_config.pexels_api_key]
    if api_config.pixabay_api_key is not None:
        config.app["pixabay_api_keys"] = [api_config.pixabay_api_key]
    if api_config.base_url is not None:
        config.app["gemini_base_url"] = api_config.base_url
    if api_config.model_name is not None:
        config.app["gemini_model_name"] = api_config.model_name

    config.save_config()

    return await get_api_configuration(current_user)

@router.get("/users", response_model=List[UserModel])
async def get_users(
    page: int = 1,
    limit: int = 10,
    search: Optional[str] = None,
    role: Optional[str] = None,
    auth_provider: Optional[str] = None,
    current_user: dict = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """Get all users with pagination and filtering"""
    
    # Get users from database with pagination
    skip = (page - 1) * limit
    db_users = UserService.get_all_users(db, skip=skip, limit=limit * 2)  # Get more for filtering
    
    users = []
    for user in db_users:
        # Apply search filter
        if search and search.lower() not in user.email.lower() and search.lower() not in user.name.lower():
            continue
            
        # Apply role filter
        if role and user.role != role:
            continue
            
        # Apply auth provider filter
        if auth_provider and user.auth_provider != auth_provider:
            continue
            
        user_model = UserModel(
            id=user.id,
            name=user.name,
            email=user.email,
            role=user.role,
            credits=user.credits,
            picture=user.picture,
            created_at=user.created_at.isoformat() if user.created_at else None,
            last_login=user.last_login.isoformat() if user.last_login else None,
            auth_provider=user.auth_provider
        )
        users.append(user_model)
    
    # Apply final pagination after filtering
    return users[:limit]

@router.put("/users/{user_id}", response_model=UserModel)
async def update_user(
    user_id: str,
    user_data: UpdateUserRequest,
    current_user: dict = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """Update user"""
    
    # Check if user exists in database
    existing_user = UserService.get_user_by_id(db, user_id)
    if not existing_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Prepare update data
    update_data = {}
    if user_data.name is not None:
        update_data['name'] = user_data.name
    if user_data.email is not None:
        update_data['email'] = user_data.email
    if user_data.role is not None:
        update_data['role'] = user_data.role
    if user_data.credits is not None:
        update_data['credits'] = user_data.credits
    
    # Update user in database
    updated_user = UserService.update_user(db, user_id, update_data)
    
    return UserModel(
        id=updated_user.id,
        name=updated_user.name,
        email=updated_user.email,
        role=updated_user.role,
        credits=updated_user.credits,
        picture=updated_user.picture,
        created_at=updated_user.created_at.isoformat() if updated_user.created_at else None,
        last_login=updated_user.last_login.isoformat() if updated_user.last_login else None,
        auth_provider=updated_user.auth_provider
    )

@router.post("/users/{user_id}/credits")
async def add_credits(
    user_id: str,
    credits_data: AddCreditsRequest,
    current_user: dict = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """Add credits to user"""
    
    # Check if user exists in database
    existing_user = UserService.get_user_by_id(db, user_id)
    if not existing_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Add credits using UserService
    updated_user = UserService.add_credits(db, user_id, credits_data.amount)
    
    return {
        "message": f"Added {credits_data.amount} credits to user",
        "new_balance": updated_user.credits
    }

@router.delete("/users/{user_id}")
async def delete_user(
    user_id: str,
    current_user: dict = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """Delete user"""
    
    # Check if user exists in database
    existing_user = UserService.get_user_by_id(db, user_id)
    if not existing_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Delete the user from database
    db.delete(existing_user)
    db.commit()
    
    return {"message": "User deleted successfully"}

@router.get("/settings", response_model=SystemSettings)
async def get_settings(current_user: dict = Depends(require_admin)):
    """Get system settings from config.toml"""

    # Load current settings from environment variables or config file
    settings = SystemSettings(
        site_name=config.ui.get("site_name", "MoneyPrinter Turbo"),
        max_video_length=int(os.getenv("MAX_VIDEO_LENGTH", "300")) if os.getenv("MAX_VIDEO_LENGTH") else config.app.get("max_video_length", 300),
        default_credits=int(os.getenv("DEFAULT_CREDITS", "100")) if os.getenv("DEFAULT_CREDITS") else config.app.get("default_credits", 100),
        maintenance_mode=os.getenv("MAINTENANCE_MODE", "false").lower() == "true" or config.app.get("maintenance_mode", False),
        hide_logs=config.ui.get("hide_log", False),
        ffmpeg_path=os.getenv("FFMPEG_PATH") or config.app.get("ffmpeg_path", ""),
        ffmpeg_ram_limit=float(os.getenv("FFMPEG_RAM_LIMIT", "7.0")) if os.getenv("FFMPEG_RAM_LIMIT") else config.app.get("ffmpeg_ram_limit", 7.0),
        max_concurrent_tasks=int(os.getenv("MAX_CONCURRENT_TASKS", "5")) if os.getenv("MAX_CONCURRENT_TASKS") else config.app.get("max_concurrent_tasks", 5),
        hide_config=os.getenv("HIDE_CONFIG", "false").lower() == "true" or config.app.get("hide_config", False)
    )
    return settings

# Voice-related Pydantic models
class VoiceModel(BaseModel):
    value: str
    label: str
    description: str
    provider: str

class VoicesByProvider(BaseModel):
    gemini: List[VoiceModel]
    openai: List[VoiceModel]
    openai_fm: List[VoiceModel]

# New Pydantic model for Credit Pricing Tier
class CreditPricingTier(BaseModel):
    from_chars: int
    to_chars: int
    cost_credits: int

def get_credit_cost_for_chars(char_count: int, db: Session = None) -> int:
    """
    Get the credit cost for a given character count based on database configuration
    """
    if db is None:
        # For backward compatibility, create a new session
        from app.database import SessionLocal
        db = SessionLocal()
        try:
            return CreditPricingService.get_credit_cost_for_chars(db, char_count)
        finally:
            db.close()
    else:
        return CreditPricingService.get_credit_cost_for_chars(db, char_count)

@router.get("/credit-pricing", response_model=List[CreditPricingTier])
async def get_credit_pricing(current_user: dict = Depends(require_admin), db: Session = Depends(get_db)):
    """Get credit pricing tiers"""
    pricing_tiers = CreditPricingService.get_all_pricing_tiers(db)
    return [
        CreditPricingTier(
            from_chars=tier.from_chars,
            to_chars=tier.to_chars,
            cost_credits=tier.cost_credits
        )
        for tier in pricing_tiers
    ]

@router.put("/credit-pricing", response_model=List[CreditPricingTier])
async def update_credit_pricing(
    new_pricing: List[CreditPricingTier],
    current_user: dict = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """Update credit pricing tiers"""
    # Convert Pydantic models to dicts
    pricing_data = [
        {
            "from_chars": tier.from_chars,
            "to_chars": tier.to_chars,
            "cost_credits": tier.cost_credits
        }
        for tier in new_pricing
    ]
    
    updated_tiers = CreditPricingService.update_all_pricing_tiers(db, pricing_data)
    
    return [
        CreditPricingTier(
            from_chars=tier.from_chars,
            to_chars=tier.to_chars,
            cost_credits=tier.cost_credits
        )
        for tier in updated_tiers
    ]

@router.put("/settings", response_model=SystemSettings)
async def update_settings(
    settings: SystemSettings,
    current_user: dict = Depends(require_admin)
):
    """Update system settings and save to config.toml"""

    # Update in-memory config
    config.ui["site_name"] = settings.site_name
    config.app["max_video_length"] = settings.max_video_length
    config.app["default_credits"] = settings.default_credits
    config.app["maintenance_mode"] = settings.maintenance_mode
    config.ui["hide_log"] = settings.hide_logs
    config.app["ffmpeg_path"] = settings.ffmpeg_path
    config.app["ffmpeg_ram_limit"] = settings.ffmpeg_ram_limit
    config.app["max_concurrent_tasks"] = settings.max_concurrent_tasks
    config.app["hide_config"] = settings.hide_config

    # Save to config file
    config.save_config()

    return settings

@router.get("/activity")
async def get_recent_activity(
    limit: int = 10,
    current_user: dict = Depends(require_admin)
):
    """Get recent activity"""
    
    # Mock activity data - replace with real database queries
    activities = [
        {
            "id": "1",
            "user": "user@example.com", 
            "action": "Generated video: 'AI Tutorial'",
            "timestamp": "2025-01-02T10:30:00Z",
            "type": "video_generation"
        },
        {
            "id": "2",
            "user": "admin@example.com",
            "action": "Updated system settings",
            "timestamp": "2025-01-02T09:15:00Z", 
            "type": "settings_update"
        },
        {
            "id": "3",
            "user": "user2@example.com",
            "action": "Signed up",
            "timestamp": "2025-01-02T08:45:00Z",
            "type": "user_registration"
        }
    ]
    
    return activities[:limit]

@router.get("/system/status", response_model=SystemStatus)
async def get_system_status(current_user: dict = Depends(require_admin)):
    """Get system status"""
    
    # Mock system status - replace with real system monitoring
    status_info = SystemStatus(
        status="healthy",
        uptime="2 days, 5 hours",
        memory_usage="45%",
        cpu_usage="12%", 
        disk_usage="67%"
    )
    
    return status_info

@router.get("/voices", response_model=VoicesByProvider)
async def get_all_voices():
    """Get all available voices organized by provider"""
    
    # Get all voices from the voice service
    all_voices = voice.get_all_voices()
    
    # Organize voices by provider
    gemini_voices = []
    openai_voices = []
    openai_fm_voices = []
    
    for voice_name in all_voices:
        if voice_name.startswith("gemini-"):
            # Parse Gemini voice
            parts = voice_name.split("-")
            if len(parts) >= 3:
                voice_id = parts[1]  # e.g., "achernar"
                gender = parts[2] if len(parts) > 2 else "Unisex"
                gemini_voices.append(VoiceModel(
                    value=voice_name,
                    label=f"{voice_id.capitalize()}",
                    description=f"{gender} voice",
                    provider="gemini"
                ))
        elif voice_name.startswith("openai_fm-"):
            # Parse OpenAI FM voice
            parts = voice_name.replace("openai_fm-", "").split("-")
            if len(parts) >= 1:
                voice_id = parts[0]  # e.g., "alloy"
                gender = parts[1] if len(parts) > 1 else "Unisex"
                openai_fm_voices.append(VoiceModel(
                    value=voice_name,
                    label=f"FM {voice_id.capitalize()}",
                    description=f"{gender} voice",
                    provider="openai_fm"
                ))
        elif voice_name.startswith("openai-"):
            # Parse OpenAI voice
            parts = voice_name.split("-")
            if len(parts) >= 3:
                voice_id = parts[1]  # e.g., "alloy"
                gender = parts[2] if len(parts) > 2 else "Unisex"
                openai_voices.append(VoiceModel(
                    value=voice_name,
                    label=f"{voice_id.capitalize()}",
                    description=f"{gender} voice",
                    provider="openai"
                ))
    
    return VoicesByProvider(
        gemini=gemini_voices,
        openai=openai_voices,
        openai_fm=openai_fm_voices
    )

@router.get("/voices/{provider}")
async def get_voices_by_provider(provider: str):
    """Get voices for a specific provider"""
    
    # Get all voices and filter by provider
    voices_by_provider = await get_all_voices()
    
    if provider == "gemini":
        return voices_by_provider.gemini
    elif provider == "openai":
        return voices_by_provider.openai
    elif provider == "openai_fm":
        return voices_by_provider.openai_fm
    else:
        raise HTTPException(
            status_code=404,
            detail=f"Unknown voice provider: {provider}"
        )
