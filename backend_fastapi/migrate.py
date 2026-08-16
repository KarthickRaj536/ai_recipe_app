import argparse
import asyncio

from app.core.database import engine, Base
from app.models import all_models  # noqa: F401, loads model metadata


async def create_schema() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Database schema created successfully.")


async def drop_schema() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    print("✅ Database schema dropped successfully.")


async def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run database schema migration helpers for backend_fastapi."
    )
    parser.add_argument(
        "command",
        choices=["create", "drop", "recreate"],
        help="create = create tables, drop = drop tables, recreate = drop then create",
    )
    args = parser.parse_args()

    if args.command == "create":
        await create_schema()
    elif args.command == "drop":
        await drop_schema()
    elif args.command == "recreate":
        await drop_schema()
        await create_schema()


if __name__ == "__main__":
    asyncio.run(main())
