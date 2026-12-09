from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey, Table, func
from sqlalchemy.orm import relationship
from app.core.database import Base

# Strapi v5 relation link tables
pantry_items_owner_links = Table(
    "pantry_items_owner_links",
    Base.metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("pantry_item_id", Integer, ForeignKey("pantry_items.id", ondelete="CASCADE")),
    Column("user_id", Integer, ForeignKey("up_users.id", ondelete="CASCADE")),
)

recipes_author_links = Table(
    "recipes_author_links",
    Base.metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("recipe_id", Integer, ForeignKey("recipes.id", ondelete="CASCADE")),
    Column("user_id", Integer, ForeignKey("up_users.id", ondelete="CASCADE")),
)

saved_recipes_user_links = Table(
    "saved_recipes_user_links",
    Base.metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("saved_recipe_id", Integer, ForeignKey("saved_recipes.id", ondelete="CASCADE")),
    Column("user_id", Integer, ForeignKey("up_users.id", ondelete="CASCADE")),
)

saved_recipes_recipe_links = Table(
    "saved_recipes_recipe_links",
    Base.metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("saved_recipe_id", Integer, ForeignKey("saved_recipes.id", ondelete="CASCADE")),
    Column("recipe_id", Integer, ForeignKey("recipes.id", ondelete="CASCADE")),
)


class User(Base):
    __tablename__ = "up_users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=True)
    confirmed = Column(Boolean, default=True)
    blocked = Column(Boolean, default=False)
    clerk_id = Column("clerk_id", String, index=True, nullable=True)
    first_name = Column("first_name", String, nullable=True)
    last_name = Column("last_name", String, nullable=True)
    image_url = Column("image_url", Text, nullable=True)
    subscription_tier = Column("subscription_tier", String, default="free")
    created_at = Column("created_at", DateTime(timezone=True), server_default=func.now())
    updated_at = Column("updated_at", DateTime(timezone=True), onupdate=func.now())

    pantry_items = relationship("PantryItem", secondary=pantry_items_owner_links, back_populates="owner")
    recipes = relationship("Recipe", secondary=recipes_author_links, back_populates="author")
    saved_recipes = relationship("SavedRecipe", secondary=saved_recipes_user_links, back_populates="user")


class PantryItem(Base):
    __tablename__ = "pantry_items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    quantity = Column(String, nullable=True)
    image_url = Column("image_url", Text, nullable=True)
    expires_at = Column("expires_at", DateTime(timezone=True), nullable=True)
    document_id = Column("document_id", String, nullable=True)
    published_at = Column("published_at", DateTime(timezone=True), nullable=True)
    created_at = Column("created_at", DateTime(timezone=True), server_default=func.now())
    updated_at = Column("updated_at", DateTime(timezone=True), onupdate=func.now())

    owner = relationship("User", secondary=pantry_items_owner_links, back_populates="pantry_items", uselist=False)


class Recipe(Base):
    __tablename__ = "recipes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, index=True)
    description = Column(Text, nullable=True)
    cuisine = Column(String, nullable=True)
    category = Column(String, nullable=True)
    ingredients = Column(Text, nullable=False)
    instructions = Column(Text, nullable=False)
    image_url = Column("image_url", Text, nullable=True)
    is_public = Column("is_public", Boolean, default=True)
    prep_time = Column("prep_time", Integer, nullable=True)
    cook_time = Column("cook_time", Integer, nullable=True)
    servings = Column(Integer, nullable=True)
    nutrition = Column(Text, nullable=True)
    tips = Column(Text, nullable=True)
    substitutions = Column(Text, nullable=True)
    document_id = Column("document_id", String, nullable=True)
    published_at = Column("published_at", DateTime(timezone=True), nullable=True)
    created_at = Column("created_at", DateTime(timezone=True), server_default=func.now())
    updated_at = Column("updated_at", DateTime(timezone=True), onupdate=func.now())

    author = relationship("User", secondary=recipes_author_links, back_populates="recipes", uselist=False)
    saved_by = relationship("SavedRecipe", secondary=saved_recipes_recipe_links, back_populates="recipe")


class SavedRecipe(Base):
    __tablename__ = "saved_recipes"

    id = Column(Integer, primary_key=True, index=True)
    saved_at = Column("saved_at", DateTime(timezone=True), server_default=func.now())
    document_id = Column("document_id", String, nullable=True)
    published_at = Column("published_at", DateTime(timezone=True), nullable=True)
    created_at = Column("created_at", DateTime(timezone=True), server_default=func.now())
    updated_at = Column("updated_at", DateTime(timezone=True), onupdate=func.now())

    user = relationship("User", secondary=saved_recipes_user_links, back_populates="saved_recipes", uselist=False)
    recipe = relationship("Recipe", secondary=saved_recipes_recipe_links, back_populates="saved_by", uselist=False)


class PushSubscription(Base):
    __tablename__ = "push_subscriptions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("up_users.id", ondelete="CASCADE"), nullable=False, index=True)
    endpoint = Column(Text, nullable=False, unique=True)
    p256dh = Column(Text, nullable=False)
    auth = Column(Text, nullable=False)
    created_at = Column("created_at", DateTime(timezone=True), server_default=func.now())
