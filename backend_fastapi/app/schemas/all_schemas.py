from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from typing import Optional, List, Any
from datetime import datetime

# --- USER SCHEMAS ---
class UserBase(BaseModel):
    model_config = ConfigDict(populate_by_name=True, from_attributes=True)

    username: str
    email: str
    firstName: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices("firstName", "first_name"),
        serialization_alias="firstName",
    )
    lastName: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices("lastName", "last_name"),
        serialization_alias="lastName",
    )
    imageUrl: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices("imageUrl", "image_url"),
        serialization_alias="imageUrl",
    )
    clerkId: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices("clerkId", "clerk_id"),
        serialization_alias="clerkId",
    )
    subscriptionTier: Optional[str] = Field(
        default="free",
        validation_alias=AliasChoices("subscriptionTier", "subscription_tier"),
        serialization_alias="subscriptionTier",
    )

class UserCreate(UserBase):
    password: Optional[str] = None
    role: Optional[Any] = None
    confirmed: Optional[bool] = True
    blocked: Optional[bool] = False

class UserUpdate(BaseModel):
    subscriptionTier: Optional[str] = Field(None, alias="subscription_tier")

class UserResponse(UserBase):
    id: int
    confirmed: bool = True
    blocked: bool = False
    createdAt: Optional[datetime] = Field(None, alias="created_at")
    updatedAt: Optional[datetime] = Field(None, alias="updated_at")

# --- PANTRY SCHEMAS ---
class PantryDataInput(BaseModel):
    name: str
    quantity: Optional[str] = ""
    imageUrl: Optional[str] = Field("", alias="image_url")
    owner: Optional[int] = None

    class Config:
        populate_by_name = True
        from_attributes = True

class PantryItemCreateWrapper(BaseModel):
    data: PantryDataInput

class PantryDataUpdate(BaseModel):
    name: Optional[str] = None
    quantity: Optional[str] = None

class PantryItemUpdateWrapper(BaseModel):
    data: PantryDataUpdate

class PantryItemResponse(BaseModel):
    id: int
    name: str
    quantity: Optional[str] = ""
    imageUrl: Optional[str] = Field("", alias="image_url")
    documentId: Optional[str] = Field(None, alias="document_id")

    class Config:
        populate_by_name = True
        from_attributes = True

class PantryItemEnvelope(BaseModel):
    data: PantryItemResponse

class PantryItemListEnvelope(BaseModel):
    data: List[PantryItemResponse]

# --- RECIPE SCHEMAS ---
class RecipeDataInput(BaseModel):
    title: str
    description: Optional[str] = None
    cuisine: Optional[str] = "other"
    category: Optional[str] = "dinner"
    ingredients: str
    instructions: str
    imageUrl: Optional[str] = Field("", alias="image_url")
    isPublic: Optional[bool] = Field(True, alias="is_public")
    prepTime: Optional[int] = Field(None, alias="prep_time")
    cookTime: Optional[int] = Field(None, alias="cook_time")
    servings: Optional[int] = None
    nutrition: Optional[str] = None
    tips: Optional[str] = None
    substitutions: Optional[str] = None
    author: Optional[int] = None

    class Config:
        populate_by_name = True
        from_attributes = True

class RecipeCreateWrapper(BaseModel):
    data: RecipeDataInput

class RecipeResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    cuisine: Optional[str] = "other"
    category: Optional[str] = "dinner"
    ingredients: str
    instructions: str
    imageUrl: Optional[str] = Field("", alias="image_url")
    isPublic: Optional[bool] = Field(True, alias="is_public")
    prepTime: Optional[int] = Field(None, alias="prep_time")
    cookTime: Optional[int] = Field(None, alias="cook_time")
    servings: Optional[int] = None
    nutrition: Optional[str] = None
    tips: Optional[str] = None
    substitutions: Optional[str] = None
    documentId: Optional[str] = Field(None, alias="document_id")

    class Config:
        populate_by_name = True
        from_attributes = True

class RecipeEnvelope(BaseModel):
    data: RecipeResponse

class RecipeListEnvelope(BaseModel):
    data: List[RecipeResponse]

# --- SAVED RECIPE SCHEMAS ---
class SavedRecipeDataInput(BaseModel):
    user: int
    recipe: int
    savedAt: Optional[str] = Field(None, alias="saved_at")

    class Config:
        populate_by_name = True
        from_attributes = True

class SavedRecipeCreateWrapper(BaseModel):
    data: SavedRecipeDataInput

class SavedRecipeResponse(BaseModel):
    id: int
    savedAt: Optional[datetime] = Field(None, alias="saved_at")
    recipe: Optional[RecipeResponse] = None

    class Config:
        populate_by_name = True
        from_attributes = True

class SavedRecipeEnvelope(BaseModel):
    data: SavedRecipeResponse

class SavedRecipeListEnvelope(BaseModel):
    data: List[SavedRecipeResponse]
