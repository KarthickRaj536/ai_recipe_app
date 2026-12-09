import json
import logging
from datetime import datetime, timedelta, timezone
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from pywebpush import webpush, WebPushException
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.core.config import settings
from app.core.database import AsyncSessionLocal
from app.models.all_models import PantryItem, PushSubscription

logger = logging.getLogger(__name__)
scheduler = AsyncIOScheduler()


async def check_expiring_pantry_items() -> int:
    """Find pantry items expiring within 3 days and send Web Push alerts."""
    now = datetime.now(timezone.utc)
    cutoff = now + timedelta(days=3)
    sent_count = 0

    async with AsyncSessionLocal() as db:
        stmt = (
            select(PantryItem)
            .options(selectinload(PantryItem.owner))
            .where(
                PantryItem.expires_at.is_not(None),
                PantryItem.expires_at <= cutoff,
                PantryItem.expires_at >= now - timedelta(days=1),
            )
        )
        result = await db.execute(stmt)
        items = result.scalars().all()

        if not items:
            return 0

        # Group expiring items by owner user_id
        by_user: dict[int, list[str]] = {}
        for item in items:
            if item.owner:
                by_user.setdefault(item.owner.id, []).append(item.name)

        if not settings.VAPID_PRIVATE_KEY or not settings.VAPID_PUBLIC_KEY:
            logger.info("VAPID keys not configured; found %d expiring items for %d users", len(items), len(by_user))
            return 0

        for user_id, names in by_user.items():
            sub_result = await db.execute(
                select(PushSubscription).where(PushSubscription.user_id == user_id)
            )
            subs = sub_result.scalars().all()
            payload = json.dumps({
                "title": "Pantry Expiry Alert",
                "body": f"Use soon: {', '.join(names[:3])}" + (f" (+{len(names) - 3} more)" if len(names) > 3 else ""),
                "url": "/pantry",
            })
            for sub in subs:
                try:
                    webpush(
                        subscription_info={
                            "endpoint": sub.endpoint,
                            "keys": {"p256dh": sub.p256dh, "auth": sub.auth},
                        },
                        data=payload,
                        vapid_private_key=settings.VAPID_PRIVATE_KEY,
                        vapid_claims={"sub": settings.VAPID_CLAIM_EMAIL},
                    )
                    sent_count += 1
                except WebPushException as exc:
                    logger.warning("WebPush failed for subscription %s: %s", sub.id, exc)

    return sent_count


def start_scheduler() -> None:
    if not scheduler.running:
        scheduler.add_job(
            check_expiring_pantry_items,
            trigger="interval",
            hours=24,
            id="pantry_expiry_check",
            replace_existing=True,
        )
        scheduler.start()


def stop_scheduler() -> None:
    if scheduler.running:
        scheduler.shutdown(wait=False)
