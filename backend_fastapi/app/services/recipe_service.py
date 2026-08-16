from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from app.models.all_models import Recipe, SavedRecipe, User
from app.schemas.all_schemas import RecipeDataInput, SavedRecipeDataInput
from datetime import datetime, timezone
import uuid

class RecipeService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_recipe_by_title_case_insensitive(self, title: str):
        stmt = (
            select(Recipe)
            .where(Recipe.title.ilike(title))
            .options(selectinload(Recipe.author))
        )
        result = await self.db.execute(stmt)
        return result.scalars().first()

    async def create_recipe(self, data: RecipeDataInput):
        recipe = Recipe(
            title=data.title,
            description=data.description,
            cuisine=data.cuisine or "other",
            category=data.category or "dinner",
            ingredients=data.ingredients,
            instructions=data.instructions,
            image_url=data.imageUrl or "",
            is_public=data.isPublic if data.isPublic is not None else True,
            prep_time=data.prepTime,
            cook_time=data.cookTime,
            servings=data.servings,
            nutrition=data.nutrition,
            tips=data.tips,
            substitutions=data.substitutions,
            document_id=str(uuid.uuid4())
        )
        if data.author:
            author = await self.db.get(User, data.author)
            if author:
                recipe.author = author
        self.db.add(recipe)
        await self.db.commit()
        await self.db.refresh(recipe)
        return recipe

    async def get_saved_recipe(self, user_id: int, recipe_id: int):
        stmt = (
            select(SavedRecipe)
            .options(selectinload(SavedRecipe.recipe), selectinload(SavedRecipe.user))
            .join(SavedRecipe.user)
            .join(SavedRecipe.recipe)
            .where(User.id == user_id, Recipe.id == recipe_id)
        )
        result = await self.db.execute(stmt)
        return result.scalars().first()

    async def save_recipe_to_user(self, user_id: int, recipe_id: int):
        existing = await self.get_saved_recipe(user_id, recipe_id)
        if existing:
            return existing

        user = await self.db.get(User, user_id)
        recipe = await self.db.get(Recipe, recipe_id)

        if not user or not recipe:
            return None

        saved = SavedRecipe(
            saved_at=datetime.now(timezone.utc),
            document_id=str(uuid.uuid4())
        )
        saved.user = user
        saved.recipe = recipe

        self.db.add(saved)
        await self.db.commit()
        # Reload the saved object with the related recipe pre-loaded to avoid
        # triggering lazy IO during response serialization (MissingGreenlet).
        stmt = (
            select(SavedRecipe)
            .options(selectinload(SavedRecipe.recipe))
            .where(SavedRecipe.id == saved.id)
        )
        result = await self.db.execute(stmt)
        saved = result.scalars().first()
        return saved

    async def remove_saved_recipe(self, saved_recipe_id: int):
        saved = await self.db.get(SavedRecipe, saved_recipe_id)
        if saved:
            await self.db.delete(saved)
            await self.db.commit()
            return True
        return False

    async def get_user_saved_recipes(self, user_id: int):
        stmt = (
            select(SavedRecipe)
            .join(SavedRecipe.user)
            .where(User.id == user_id)
            .options(selectinload(SavedRecipe.recipe))
            .order_by(SavedRecipe.saved_at.desc())
        )
        result = await self.db.execute(stmt)
        return result.scalars().all()
