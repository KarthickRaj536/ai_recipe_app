from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.all_models import User
from app.schemas.all_schemas import UserCreate, UserUpdate
import uuid

class UserService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_clerk_id(self, clerk_id: str):
        result = await self.db.execute(select(User).where(User.clerk_id == clerk_id))
        return result.scalars().first()

    async def get_by_id(self, user_id: int):
        result = await self.db.execute(select(User).where(User.id == user_id))
        return result.scalars().first()

    async def create_user(self, user_in: UserCreate):
        user = User(
            username=user_in.username,
            email=user_in.email,
            password=user_in.password,
            confirmed=user_in.confirmed,
            blocked=user_in.blocked,
            clerk_id=user_in.clerkId,
            first_name=user_in.firstName,
            last_name=user_in.lastName,
            image_url=user_in.imageUrl,
            subscription_tier=user_in.subscriptionTier or "free"
        )
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def update_user_tier(self, user_id: int, subscription_tier: str):
        user = await self.get_by_id(user_id)
        if user:
            user.subscription_tier = subscription_tier
            await self.db.commit()
            await self.db.refresh(user)
        return user
