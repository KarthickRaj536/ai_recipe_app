from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from app.models.all_models import PantryItem, User
from app.schemas.all_schemas import PantryDataInput, PantryDataUpdate
import uuid

class PantryService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_user_pantry(self, user_id: int):
        stmt = (
            select(PantryItem)
            .join(PantryItem.owner)
            .where(User.id == user_id)
            .order_by(PantryItem.created_at.desc())
        )
        result = await self.db.execute(stmt)
        return result.scalars().all()

    async def create_pantry_item(self, data: PantryDataInput):
        item = PantryItem(
            name=data.name,
            quantity=data.quantity or "",
            image_url=data.imageUrl or "",
            document_id=str(uuid.uuid4())
        )
        if data.owner:
            owner = await self.db.get(User, data.owner)
            if owner:
                item.owner = owner
        self.db.add(item)
        await self.db.commit()
        await self.db.refresh(item)
        return item

    async def update_pantry_item(self, item_id: int, data: PantryDataUpdate):
        item = await self.db.get(PantryItem, item_id)
        if not item:
            return None
        if data.name is not None:
            item.name = data.name
        if data.quantity is not None:
            item.quantity = data.quantity
        await self.db.commit()
        await self.db.refresh(item)
        return item

    async def delete_pantry_item(self, item_id: int):
        item = await self.db.get(PantryItem, item_id)
        if item:
            await self.db.delete(item)
            await self.db.commit()
            return True
        return False
