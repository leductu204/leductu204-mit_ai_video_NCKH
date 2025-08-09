"""
Database-backed authentication controller
"""
from fastapi import APIRouter, HTTPException, Depends, status, Header
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from google.oauth2 import id_token
from google.auth.transport import requests
from sqlalchemy.orm import Session
import os
import jwt
import datetime
from typing import Optional
import httpx

from app.database import get_db
from app.services.database_service import UserService

router = APIRouter(prefix="/api/auth", tags=["authentication"])

# Pydantic models
class LoginRequest(BaseModel):
    email: str
    password: str

class GoogleLoginRequest(BaseModel):
    token: str

class GoogleCodeExchangeRequest(BaseModel):
    code: str

class UserResponse(BaseModel):
    id: str
    name: str
    email: str
    role: str
    credits: int
    picture: Optional[str] = None

class AuthResponse(BaseModel):
    token: str
    user: UserResponse

# Google OAuth configuration
GOOGLE_CLIENT_ID = os.getenv('GOOGLE_CLIENT_ID', '')
GOOGLE_CLIENT_SECRET = os.getenv('GOOGLE_CLIENT_SECRET', '')
JWT_SECRET = os.getenv('JWT_SECRET', 'your-secret-key-here')

# Default credits for new users
DEFAULT_CREDITS = 100

def generate_jwt_token(user):
    """Generate JWT token for user"""
    payload = {
        'user_id': user.id,
        'email': user.email,
        'role': user.role,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(days=7)
    }
    return jwt.encode(payload, JWT_SECRET, algorithm='HS256')

def verify_jwt_token(token):
    """Verify JWT token"""
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=['HS256'])
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

def get_current_user_from_token(authorization: str = Header(None, alias="Authorization"), db: Session = Depends(get_db)):
    """Get current user from JWT token"""
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="No token provided"
        )

    if authorization.startswith('Bearer '):
        token = authorization[7:]
    else:
        token = authorization

    payload = verify_jwt_token(token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )

    # Verify user still exists in database
    user = UserService.get_user_by_id(db, payload['user_id'])
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )

    return payload

def get_user_credits(user_id: str, db: Session) -> int:
    """Get user's current credit balance"""
    user = UserService.get_user_by_id(db, user_id)
    if not user:
        return 0
    return user.credits

def has_sufficient_credits(user_id: str, required_credits: int, db: Session = None) -> bool:
    """Check if user has sufficient credits"""
    if db is None:
        # This is for backward compatibility - in practice, always pass db
        raise ValueError("Database session required")
    
    current_credits = get_user_credits(user_id, db)
    return current_credits >= required_credits

def deduct_credits(user_id: str, credits_to_deduct: int, db: Session = None) -> bool:
    """Deduct credits from user account. Returns True if successful, False if insufficient credits"""
    if db is None:
        # This is for backward compatibility - in practice, always pass db  
        raise ValueError("Database session required")
    
    return UserService.deduct_credits(db, user_id, credits_to_deduct)

@router.post("/login", response_model=AuthResponse)
async def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    """Regular email/password login"""
    email = login_data.email
    password = login_data.password

    # Mock authentication for test users (replace with real authentication)
    if email == 'admin@example.com' and password == 'password':
        # Check if user exists, if not create
        user = UserService.get_user_by_email(db, email)
        if not user:
            user_data = {
                'id': '1',
                'name': 'Admin User',
                'email': 'admin@example.com',
                'role': 'admin',
                'credits': 1000,
                'auth_provider': 'email'
            }
            user = UserService.create_user(db, user_data)
        else:
            # Update last login
            UserService.update_user(db, user.id, {'last_login': datetime.datetime.utcnow()})
            
    elif email == 'user@example.com' and password == 'password':
        # Check if user exists, if not create
        user = UserService.get_user_by_email(db, email)
        if not user:
            user_data = {
                'id': '2',
                'name': 'Regular User',
                'email': 'user@example.com',
                'role': 'user',
                'credits': DEFAULT_CREDITS,
                'auth_provider': 'email'
            }
            user = UserService.create_user(db, user_data)
        else:
            # Update last login
            UserService.update_user(db, user.id, {'last_login': datetime.datetime.utcnow()})
    else:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    token = generate_jwt_token(user)

    return AuthResponse(
        token=token,
        user=UserResponse(
            id=user.id,
            name=user.name,
            email=user.email,
            role=user.role,
            credits=user.credits,
            picture=user.picture
        )
    )

@router.post("/google", response_model=AuthResponse)
async def google_login(google_data: GoogleLoginRequest, db: Session = Depends(get_db)):
    """Google OAuth login"""
    google_token = google_data.token

    try:
        # Verify Google token
        idinfo = id_token.verify_oauth2_token(
            google_token,
            requests.Request(),
            GOOGLE_CLIENT_ID
        )

        # Get user info from Google token
        google_user_id = idinfo['sub']
        email = idinfo['email']
        name = idinfo['name']
        picture = idinfo.get('picture', '')

        # Check if user exists or create new user
        user = UserService.get_user_by_id(db, google_user_id)
        
        if user:
            # Update existing user's info and last login
            update_data = {
                'name': name,
                'email': email,
                'picture': picture,
                'last_login': datetime.datetime.utcnow()
            }
            user = UserService.update_user(db, google_user_id, update_data)
        else:
            # Create new user
            user_data = {
                'id': google_user_id,
                'name': name,
                'email': email,
                'picture': picture,
                'role': 'admin' if 'admin' in email else 'user',
                'credits': DEFAULT_CREDITS,
                'auth_provider': 'google'
            }
            user = UserService.create_user(db, user_data)

        # Generate JWT token
        token = generate_jwt_token(user)

        return AuthResponse(
            token=token,
            user=UserResponse(
                id=user.id,
                name=user.name,
                email=user.email,
                role=user.role,
                credits=user.credits,
                picture=user.picture
            )
        )

    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Google token"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.get("/me", response_model=UserResponse)
async def get_current_user(current_user: dict = Depends(get_current_user_from_token), db: Session = Depends(get_db)):
    """Get current user info"""
    user_id = current_user['user_id']
    user = UserService.get_user_by_id(db, user_id)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return UserResponse(
        id=user.id,
        name=user.name,
        email=user.email,
        role=user.role,
        credits=user.credits,
        picture=user.picture
    )

@router.get("/profile", response_model=UserResponse)
async def get_user_profile(current_user: dict = Depends(get_current_user_from_token), db: Session = Depends(get_db)):
    """Get user profile with usage data"""
    user_id = current_user['user_id']
    user = UserService.get_user_by_id(db, user_id)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return UserResponse(
        id=user.id,
        name=user.name,
        email=user.email,
        role=user.role,
        credits=user.credits,
        picture=user.picture
    )

@router.post("/logout")
async def logout(current_user: dict = Depends(get_current_user_from_token)):
    """Logout user"""
    # In a real app, you might want to blacklist the token
    return {"message": "Logged out successfully"}

# Google OAuth authorization URL
@router.get("/google/authorize")
async def google_authorize():
    """Redirect to Google OAuth authorization"""
    from urllib.parse import urlencode

    # Use environment variable for redirect URI to support both local and production
    import os
    redirect_uri = os.getenv('OAUTH_REDIRECT_URI', 'http://127.0.0.1:3000/authorize')
    
    params = {
        'client_id': GOOGLE_CLIENT_ID,
        'redirect_uri': redirect_uri,
        'scope': 'openid email profile',
        'response_type': 'code',
        'access_type': 'offline',
        'prompt': 'consent'
    }

    auth_url = f"https://accounts.google.com/o/oauth2/auth?{urlencode(params)}"
    print('Redirecting to Google OAuth:', auth_url)
    return RedirectResponse(url=auth_url)

@router.post("/google/exchange", response_model=AuthResponse)
async def google_exchange_code(exchange_data: GoogleCodeExchangeRequest, db: Session = Depends(get_db)):
    """Exchange Google authorization code for JWT token"""
    code = exchange_data.code
    print(f'Received authorization code: {code}')
    
    try:
        print('Attempting to exchange auth code for access token...')
        # Exchange authorization code for access token
        token_url = 'https://oauth2.googleapis.com/token'
        # Use environment variable for redirect URI to support both local and production
        redirect_uri = os.getenv('OAUTH_REDIRECT_URI', 'http://127.0.0.1:3000/authorize')
        
        token_data = {
            'client_id': GOOGLE_CLIENT_ID,
            'client_secret': GOOGLE_CLIENT_SECRET,
            'code': code,
            'grant_type': 'authorization_code',
            'redirect_uri': redirect_uri
        }

        async with httpx.AsyncClient() as client:
            token_response = await client.post(token_url, data=token_data)
            print(f'Response status code: {token_response.status_code}')
            print(f'Response text: {token_response.text}')
            
            if token_response.status_code != 200:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Failed to exchange code: {token_response.text}"
                )
            
            token_json = token_response.json()
            print(f'Token response: {token_json}')

            if 'access_token' not in token_json:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Failed to get access token"
                )

            # Get user info from Google
            user_info_url = f"https://www.googleapis.com/oauth2/v2/userinfo?access_token={token_json['access_token']}"
            user_response = await client.get(user_info_url)
            if user_response.status_code != 200:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Failed to get user info from Google"
                )
            user_info = user_response.json()
            print(f'User info: {user_info}')

        # Create or update user in database
        google_user_id = user_info['id']
        user = UserService.get_user_by_id(db, google_user_id)
        
        if user:
            # Update existing user's info and last login
            update_data = {
                'name': user_info['name'],
                'email': user_info['email'],
                'picture': user_info.get('picture', ''),
                'last_login': datetime.datetime.utcnow()
            }
            user = UserService.update_user(db, google_user_id, update_data)
        else:
            # Create new user
            user_data = {
                'id': google_user_id,
                'name': user_info['name'],
                'email': user_info['email'],
                'picture': user_info.get('picture', ''),
                'role': 'admin' if 'admin' in user_info['email'] else 'user',
                'credits': DEFAULT_CREDITS,
                'auth_provider': 'google'
            }
            user = UserService.create_user(db, user_data)

        # Generate JWT token
        jwt_token = generate_jwt_token(user)

        return AuthResponse(
            token=jwt_token,
            user=UserResponse(
                id=user.id,
                name=user.name,
                email=user.email,
                role=user.role,
                credits=user.credits,
                picture=user.picture
            )
        )

    except HTTPException:
        raise
    except Exception as e:
        print(f'Error during token exchange: {str(e)}')
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

# Keep the old users_db for backward compatibility during migration
users_db = {}  # Empty dict to avoid import errors
