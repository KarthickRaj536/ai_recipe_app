from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.core.security import verify_token
from app.services.recipe_service import RecipeService
from app.schemas.all_schemas import (
    RecipeCreateWrapper,
    RecipeEnvelope,
    RecipeListEnvelope,
    SavedRecipeCreateWrapper,
    SavedRecipeEnvelope,
    SavedRecipeListEnvelope
)
from urllib.parse import unquote

recipes_router = APIRouter(prefix="/recipes", tags=["recipes"])
saved_recipes_router = APIRouter(prefix="/saved-recipes", tags=["saved-recipes"])

@recipes_router.get("", response_model=RecipeListEnvelope, dependencies=[Depends(verify_token)])
async def get_recipes(request: Request, db: AsyncSession = Depends(get_db)):
    # Parse ?filters[title][$eqi]=Apple%20Cake
    title = None
    for key, val in request.query_params.items():
        if "title" in key:
            title = unquote(val)
            break

    if not title:
        return {"data": []}

    service = RecipeService(db)
    recipe = await service.get_recipe_by_title_case_insensitive(title)
    return {"data": [recipe]} if recipe else {"data": []}

@recipes_router.post("", response_model=RecipeEnvelope, dependencies=[Depends(verify_token)])
async def create_recipe(body: RecipeCreateWrapper, db: AsyncSession = Depends(get_db)):
    service = RecipeService(db)
    recipe = await service.create_recipe(body.data)
    return {"data": recipe}

# --- SAVED RECIPES ENDPOINTS ---

@saved_recipes_router.get("", response_model=SavedRecipeListEnvelope, dependencies=[Depends(verify_token)])
async def get_saved_recipes(request: Request, db: AsyncSession = Depends(get_db)):
    # Parse ?filters[user][id][$eq]=X & ?filters[recipe][id][$eq]=Y
    user_id = None
    recipe_id = None

    for key, val in request.query_params.items():
        if "user" in key and "id" in key:
            try:
                user_id = int(val)
            except ValueError:
                pass
        elif "recipe" in key and "id" in key:
            try:
                recipe_id = int(val)
            except ValueError:
                pass

    service = RecipeService(db)

    if user_id and recipe_id:
        saved = await service.get_saved_recipe(user_id, recipe_id)
        return {"data": [saved]} if saved else {"data": []}
    elif user_id:
        saved_list = await service.get_user_saved_recipes(user_id)
        return {"data": saved_list}

    return {"data": []}

@saved_recipes_router.post("", response_model=SavedRecipeEnvelope, dependencies=[Depends(verify_token)])
async def save_recipe(body: SavedRecipeCreateWrapper, db: AsyncSession = Depends(get_db)):
    service = RecipeService(db)
    saved = await service.save_recipe_to_user(body.data.user, body.data.recipe)
    if not saved:
        raise HTTPException(status_code=400, detail="Failed to save recipe")
    return {"data": saved}

@saved_recipes_router.delete("/{saved_id}", dependencies=[Depends(verify_token)])
async def remove_saved_recipe(saved_id: int, db: AsyncSession = Depends(get_db)):
    service = RecipeService(db)
    success = await service.remove_saved_recipe(saved_id)
    if not success:
        raise HTTPException(status_code=404, detail="Saved recipe relation not found")
    return {"data": {"id": saved_id}}
