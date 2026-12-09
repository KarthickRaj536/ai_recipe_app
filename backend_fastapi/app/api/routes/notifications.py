from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.database import get_db
from app.models.all_models import PushSubscription
from app.services.scheduler import check_expiring_pantry_items

router = APIRouter(prefix="/notifications", tags=["notifications"])


class PushKeys(BaseModel):
    p256dh: str
    auth: str


class SubscribeRequest(BaseModel):
    user_id: int
    endpoint: str
    keys: PushKeys


@router.get("/vapid-public-key")
async def get_vapid_public_key():
    return {"publicKey": settings.VAPID_PUBLIC_KEY}


@router.post("/subscribe")
async def subscribe_push(
    payload: SubscribeRequest,
    db: AsyncSession = Depends(get_db),
):
    existing = await db.execute(
        select(PushSubscription).where(PushSubscription.endpoint == payload.endpoint)
    )
    sub = existing.scalar_one_or_none()
    if sub:
        sub.user_id = payload.user_id
        sub.p256dh = payload.keys.p256dh
        sub.auth = payload.keys.auth
    else:
        sub = PushSubscription(
            user_id=payload.user_id,
            endpoint=payload.endpoint,
            p256dh=payload.keys.p256dh,
            auth=payload.keys.auth,
        )
        db.add(sub)
    await db.commit()
    return {"status": "subscribed"}


@router.post("/check-expiring")
async def trigger_expiry_check():
    if not settings.VAPID_PRIVATE_KEY or not settings.VAPID_PUBLIC_KEY:
        raise HTTPException(
            status_code=400,
            detail="VAPID_PUBLIC_KEY and VAPID_PRIVATE_KEY must be configured",
        )
    sent = await check_expiring_pantry_items()
    return {"sent": sent}
