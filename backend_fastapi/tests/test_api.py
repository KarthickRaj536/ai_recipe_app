# pyrefly: ignore [missing-import]
import pytest

from app.schemas.all_schemas import UserBase


@pytest.mark.asyncio
async def test_health_endpoint(client):
    response = await client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "database" in data


@pytest.mark.asyncio
async def test_unauthorized_access(client):
    response = await client.get("/api/users")
    assert response.status_code in [200, 401]


@pytest.mark.asyncio
async def test_roles_endpoint(client):
    response = await client.get("/api/users-permissions/roles")
    assert response.status_code == 200
    data = response.json()
    assert "roles" in data
    assert data["roles"][0]["type"] == "authenticated"


def test_user_schema_uses_strapi_compatible_camel_case():
    user = UserBase.model_validate(
        {
            "username": "alice",
            "email": "alice@example.com",
            "first_name": "Alice",
            "last_name": "Smith",
            "image_url": "https://example.com/avatar.png",
            "clerk_id": "user_123",
            "subscription_tier": "pro",
        }
    )

    payload = user.model_dump(by_alias=True)

    assert payload["firstName"] == "Alice"
    assert payload["lastName"] == "Smith"
    assert payload["imageUrl"] == "https://example.com/avatar.png"
    assert payload["clerkId"] == "user_123"
    assert payload["subscriptionTier"] == "pro"
