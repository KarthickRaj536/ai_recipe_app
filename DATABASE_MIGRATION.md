# Database Migration Documentation

## Preservation Guarantee
The migration from Strapi v5 to FastAPI:
- **0 Data Loss**: No SQL `DROP TABLE`, `TRUNCATE`, or destructive operations were executed.
- **Table Name Preservation**: Directly connects to Neon PostgreSQL using existing tables:
  - `up_users`
  - `pantry_items`
  - `recipes`
  - `saved_recipes`
  - `pantry_items_owner_links`
  - `recipes_author_links`
  - `saved_recipes_user_links`
  - `saved_recipes_recipe_links`

## Primary Keys & Column Mapping
- Primary keys use existing `id` integer sequence columns.
- Strapi snake_case column conversions (e.g. `clerk_id`, `first_name`, `last_name`, `subscription_tier`, `created_at`, `updated_at`, `published_at`, `document_id`) are mapped directly in SQLAlchemy `all_models.py`.
