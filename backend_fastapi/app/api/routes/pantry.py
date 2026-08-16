from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.core.security import verify_token
from app.services.pantry_service import PantryService
from app.schemas.all_schemas import (
    PantryItemCreateWrapper,
    PantryItemUpdateWrapper,
    PantryItemEnvelope,
    PantryItemListEnvelope,
    PantryItemResponse
)

router = APIRouter(prefix="/pantry-items", tags=["pantry-items"])

@router.get("", response_model=PantryItemListEnvelope, dependencies=[Depends(verify_token)])
async def get_pantry_items(request: Request, db: AsyncSession = Depends(get_db)):
    # Parse ?filters[owner][id][$eq]=123
    owner_id = None
    for key, val in request.query_params.items():
        if "owner" in key and "id" in key:
            try:
                owner_id = int(val)
            except ValueError:
                pass
            break

    if not owner_id:
        return {"data": []}

    service = PantryService(db)
    items = await service.get_user_pantry(owner_id)
    return {"data": items}

@router.post("", response_model=PantryItemEnvelope, dependencies=[Depends(verify_token)])
async def create_pantry_item(body: PantryItemCreateWrapper, db: AsyncSession = Depends(get_db)):
    service = PantryService(db)
    item = await service.create_pantry_item(body.data)
    return {"data": item}

@router.put("/{item_id}", response_model=PantryItemEnvelope, dependencies=[Depends(verify_token)])
async def update_pantry_item(item_id: int, body: PantryItemUpdateWrapper, db: AsyncSession = Depends(get_db)):
    service = PantryService(db)
    item = await service.update_pantry_item(item_id, body.data)
    if not item:
        raise HTTPException(status_code=404, detail="Pantry item not found")
    return {"data": item}

@router.delete("/{item_id}", dependencies=[Depends(verify_token)])
async def delete_pantry_item(item_id: int, db: AsyncSession = Depends(get_db)):
    service = PantryService(db)
    success = await service.delete_pantry_item(item_id)
    if not success:
        raise HTTPException(status_code=404, detail="Pantry item not found")
    return {"data": {"id": item_id}}
