from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.core.security import verify_token
from app.services.user_service import UserService
from app.schemas.all_schemas import UserCreate, UserUpdate, UserResponse
from typing import List, Optional
import re

router = APIRouter(prefix="/users", tags=["users"])

@router.get("", response_model=List[UserResponse], dependencies=[Depends(verify_token)])
async def get_users(request: Request, db: AsyncSession = Depends(get_db)):
    clerk_id = request.query_params.get("clerkId") or request.query_params.get("clerk_id")

    if not clerk_id:
        for key, val in request.query_params.items():
            if "clerkId" in key or "clerk_id" in key:
                clerk_id = val
                break

    service = UserService(db)
    if clerk_id:
        user = await service.get_by_clerk_id(clerk_id)
        return [user] if user else []
    return []


@router.get("/by-clerk/{clerk_id}", response_model=Optional[UserResponse], dependencies=[Depends(verify_token)])
async def get_user_by_clerk_id(clerk_id: str, db: AsyncSession = Depends(get_db)):
    service = UserService(db)
    return await service.get_by_clerk_id(clerk_id)

@router.post("", response_model=UserResponse, dependencies=[Depends(verify_token)])
async def create_user(user_in: UserCreate, db: AsyncSession = Depends(get_db)):
    service = UserService(db)
    existing = await service.get_by_clerk_id(user_in.clerkId) if user_in.clerkId else None
    if existing:
        return existing
    return await service.create_user(user_in)

@router.put("/{user_id}", response_model=UserResponse, dependencies=[Depends(verify_token)])
async def update_user(user_id: int, user_in: UserUpdate, db: AsyncSession = Depends(get_db)):
    service = UserService(db)
    if user_in.subscriptionTier:
        updated = await service.update_user_tier(user_id, user_in.subscriptionTier)
        if not updated:
            raise HTTPException(status_code=404, detail="User not found")
        return updated
    user = await service.get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# Compatibility route for Strapi roles
roles_router = APIRouter(prefix="/users-permissions", tags=["roles"])

@roles_router.get("/roles")
async def get_roles():
    return {
        "roles": [
            {
                "id": 1,
                "name": "Authenticated",
                "description": "Default role for authenticated user",
                "type": "authenticated"
            }
        ]
    }
