from datetime import datetime, timedelta, timezone
import uuid
from typing import Dict, Any, Optional

from fastapi import APIRouter, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

from app.core.security import create_access_token, verify_password, get_password_hash
from app.schemas.auth import UserCreate, UserLogin, Token
from app.core.config import settings
from app.core.db import get_database

UserInDB = Dict[str, Any]

router = APIRouter()

@router.post("/register", response_model=Token)
async def register(user: UserCreate) -> Token:
    """Register a new user."""
    db = get_database()
    
    # Check if user already exists
    existing_user = await db.users.find_one({"email": user.email})
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new user
    user_id = str(uuid.uuid4())
    hashed_password = get_password_hash(user.password)
    new_user: UserInDB = {
        "id": user_id,
        "email": user.email,
        "hashed_password": hashed_password,
        "is_active": True,
        "created_at": datetime.now(timezone.utc)
    }
    
    try:
        result = await db.users.insert_one(new_user)
        if not result.acknowledged:
            raise Exception("Insert operation failed")
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Could not create user: {str(e)}"
        )
    
    # Create access token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        subject=user_id,
        expires_delta=access_token_expires
    )
    
    return Token(access_token=access_token, token_type="bearer")

@router.post("/login", response_model=Token)
async def login(user: UserLogin) -> Token:
    """Authenticate and login a user."""
    db = get_database()
    
    # Find user by email
    db_user: Optional[UserInDB] = await db.users.find_one({"email": user.email})
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    try:
        # Verify password
        if not verify_password(user.password, db_user["hashed_password"]):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Check if user is active
        if not db_user.get("is_active", False):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User account is disabled",
                headers={"WWW-Authenticate": "Bearer"},
            )
            
        user_id = db_user["id"]
        if not user_id:
            raise ValueError("User ID is missing")
            
    except (KeyError, ValueError) as e:
        # Handle case where required fields are missing
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Invalid user data in database: {str(e)}"
        )
    
    # Create access token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        subject=user_id,
        expires_delta=access_token_expires
    )
    
    return Token(access_token=access_token, token_type="bearer")