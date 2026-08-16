# Strapi → FastAPI Migration Analysis

## 1. Executive Summary & Architecture

This document provides the complete technical analysis and blueprint for migrating the backend of the **AI Recipe App** from **Strapi v5** to **Python FastAPI**, preserving the existing **Neon PostgreSQL** database, data, and application functionality while minimizing frontend changes.

```text
               ┌───────────────────────────┐
               │      Next.js Frontend     │
               │ (Server Actions & Server) │
               └─────────────┬─────────────┘
                             │
                             │ HTTP/REST Calls
                             ▼
               ┌───────────────────────────┐
               │      FastAPI Backend      │
               │  - Routers & Dependencies │
               │  - Pydantic Schemas       │
               │  - Service Layer          │
               │  - Async SQLAlchemy 2.0    │
               └─────────────┬─────────────┘
                             │
                             │ PostgreSQL / SSL
                             ▼
               ┌───────────────────────────┐
               │      Neon PostgreSQL      │
               │ (Existing Strapi Tables)  │
               └───────────────────────────┘
```

---

## 2. Current Strapi Backend Analysis

* **Strapi Version**: `5.50.1` (`@strapi/strapi`)
* **Database Driver**: `pg` v8.20.0 connecting to Neon PostgreSQL (`DATABASE_CLIENT=postgres`).
* **Plugins**: `@strapi/plugin-users-permissions` (5.50.1), `@strapi/plugin-cloud`.

### Content Types (Collection Types)
1. **`up_users`** (`plugin::users-permissions.user`)
   - Custom fields added to standard Strapi user: `clerkId` (string), `firstName` (string), `lastName` (string), `imageUrl` (string), `subscriptionTier` (string, e.g. "free" / "pro").
   - Relations: Has many `pantry_items`, `recipes`, `saved_recipes`.
2. **`pantry_items`** (`api::pantry-item.pantry-item`)
   - Attributes: `name` (string, required), `quantity` (string), `imageUrl` (string).
   - Relations: `owner` (many-to-one with `up_users`).
   - Options: `draftAndPublish: true` (creates `published_at`).
3. **`recipes`** (`api::recipe.recipe`)
   - Attributes: `title` (string, required), `description` (richtext), `cuisine` (enum: 22 values), `category` (enum: breakfast, lunch, dinner, snack, dessert), `ingredients` (text, stores JSON array string), `instructions` (text, stores JSON array string), `imageUrl` (string), `isPublic` (boolean, default: true), `prepTime` (integer), `cookTime` (integer), `servings` (integer), `nutrition` (text, stores JSON string), `tips` (text, stores JSON string), `substitutions` (text, stores JSON string).
   - Relations: `author` (many-to-one with `up_users`), `saved_recipes` (one-to-many with `saved_recipes`).
   - Options: `draftAndPublish: true`.
4. **`saved_recipes`** (`api::saved-recipe.saved-recipe`)
   - Attributes: `savedAt` (datetime).
   - Relations: `user` (many-to-one with `up_users`), `recipe` (many-to-one with `recipes`).
   - Options: `draftAndPublish: true`.

---

## 3. Next.js Frontend Integration & API Dependency Analysis

The Next.js frontend uses **Clerk** for user authentication and **Server Actions** (`actions/pantry.actions.js`, `actions/recipe.actions.js`) + `lib/checkUser.js` to communicate with Strapi via REST requests using a Strapi API token (`STRAPI_API_TOKEN`).

### Endpoints Used by Frontend

| Method | Current Strapi Endpoint | Query Parameters / Body | Frontend Consumer | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/users` | `?filters[clerkId][$eq]={clerkId}` | `lib/checkUser.js` | Find user by Clerk ID |
| `PUT` | `/api/users/{id}` | `{ subscriptionTier }` | `lib/checkUser.js` | Sync user subscription tier |
| `GET` | `/api/users-permissions/roles` | None | `lib/checkUser.js` | Fetch authenticated role ID |
| `POST` | `/api/users` | User creation body with `clerkId`, `email`, `role`, etc. | `lib/checkUser.js` | Create user record in DB |
| `POST` | `/api/pantry-items` | `{ data: { name, quantity, imageUrl, owner } }` | `actions/pantry.actions.js` | Add item(s) to user pantry |
| `GET` | `/api/pantry-items` | `?filters[owner][id][$eq]={userId}&sort=createdAt:desc` | `actions/pantry.actions.js` | Get user pantry items |
| `DELETE` | `/api/pantry-items/{id}` | None | `actions/pantry.actions.js` | Delete pantry item |
| `PUT` | `/api/pantry-items/{id}` | `{ data: { name, quantity } }` | `actions/pantry.actions.js` | Update pantry item |
| `GET` | `/api/recipes` | `?filters[title][$eqi]={title}&populate=*` | `actions/recipe.actions.js` | Search existing recipe by title |
| `POST` | `/api/recipes` | `{ data: { title, description, cuisine, category, ingredients, instructions, ... author } }` | `actions/recipe.actions.js` | Save AI-generated recipe to DB |
| `GET` | `/api/saved-recipes` | `?filters[user][id][$eq]={userId}&filters[recipe][id][$eq]={recipeId}` | `actions/recipe.actions.js` | Check if recipe is bookmarked |
| `POST` | `/api/saved-recipes` | `{ data: { user, recipe, savedAt } }` | `actions/recipe.actions.js` | Bookmark recipe |
| `DELETE` | `/api/saved-recipes/{id}` | None | `actions/recipe.actions.js` | Unbookmark recipe |
| `GET` | `/api/saved-recipes` | `?filters[user][id][$eq]={userId}&populate[recipe][populate]=*&sort=savedAt:desc` | `actions/recipe.actions.js` | Get user's saved recipes |

---

## 4. Database Schema & Conventions (Strapi v5 PostgreSQL)

Strapi v5 PostgreSQL naming conventions:
- Primary key: `id` (`SERIAL` / `INTEGER` primary key).
- User table: `up_users` (`id`, `username`, `email`, `password`, `confirmed`, `blocked`, `clerk_id`, `first_name`, `last_name`, `image_url`, `subscription_tier`, `created_at`, `updated_at`).
- Pantry Items table: `pantry_items` (`id`, `name`, `quantity`, `image_url`, `created_at`, `updated_at`, `published_at`, `document_id`).
- Recipes table: `recipes` (`id`, `title`, `description`, `cuisine`, `category`, `ingredients`, `instructions`, `image_url`, `is_public`, `prep_time`, `cook_time`, `servings`, `nutrition`, `tips`, `substitutions`, `created_at`, `updated_at`, `published_at`, `document_id`).
- Saved Recipes table: `saved_recipes` (`id`, `saved_at`, `created_at`, `updated_at`, `published_at`, `document_id`).

---

## 5. API Mapping (Strapi → FastAPI → Next.js)

```text
Strapi Endpoint                                FastAPI Endpoint                         Next.js Consumer
─────────────────────────────────────────────  ───────────────────────────────────────  ────────────────────────────
GET  /api/users?filters[clerkId][$eq]=:id  →  GET  /api/users?filters[clerkId][$eq]=  →  lib/checkUser.js
PUT  /api/users/:id                        →  PUT  /api/users/:id                  →  lib/checkUser.js
GET  /api/users-permissions/roles          →  GET  /api/users-permissions/roles    →  lib/checkUser.js (mocked/compat)
POST /api/users                            →  POST /api/users                      →  lib/checkUser.js
GET  /api/pantry-items?filters...          →  GET  /api/pantry-items               →  actions/pantry.actions.js
POST /api/pantry-items                     →  POST /api/pantry-items              →  actions/pantry.actions.js
PUT  /api/pantry-items/:id                 →  PUT  /api/pantry-items/:id          →  actions/pantry.actions.js
DELETE /api/pantry-items/:id               →  DELETE /api/pantry-items/:id        →  actions/pantry.actions.js
GET  /api/recipes?filters...               →  GET  /api/recipes                    →  actions/recipe.actions.js
POST /api/recipes                          →  POST /api/recipes                   →  actions/recipe.actions.js
GET  /api/saved-recipes?filters...         →  GET  /api/saved-recipes              →  actions/recipe.actions.js
POST /api/saved-recipes                    →  POST /api/saved-recipes             →  actions/recipe.actions.js
DELETE /api/saved-recipes/:id              →  DELETE /api/saved-recipes/:id         →  actions/recipe.actions.js
```

FastAPI will be designed to support **both** direct Strapi-formatted request/response structures (wrapped in `{ "data": ... }`) and filter query parameters (`filters[clerkId][$eq]`), eliminating the need to rewrite complex frontend parsing logic!

---

## 6. Authentication & Authorization Strategy

* **Authentication**: The frontend uses Clerk for user management. When server actions query backend APIs, they use a static Bearer Token (`STRAPI_API_TOKEN`).
* **FastAPI Auth**: FastAPI will validate `Authorization: Bearer <API_TOKEN>` against configured `STRAPI_API_TOKEN` / `API_TOKEN`.
* **User Identity**: The user identity (`clerkId`) is resolved via `checkUser()` or passed in query/body filters.

---

## 7. Recommended FastAPI Project Architecture

```text
backend_fastapi/
├── app/
│   ├── main.py
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   └── security.py
│   ├── models/
│   │   ├── user.py
│   │   ├── pantry.py
│   │   ├── recipe.py
│   │   └── saved_recipe.py
│   ├── schemas/
│   │   ├── user.py
│   │   ├── pantry.py
│   │   ├── recipe.py
│   │   └── saved_recipe.py
│   ├── api/
│   │   ├── deps.py
│   │   └── routes/
│   │       ├── users.py
│   │       ├── pantry.py
│   │       ├── recipes.py
│   │       ├── saved_recipes.py
│   │       └── health.py
│   └── services/
│       ├── user_service.py
│       ├── pantry_service.py
│       └── recipe_service.py
├── alembic/
├── tests/
│   ├── conftest.py
│   ├── test_users.py
│   ├── test_pantry.py
│   └── test_recipes.py
├── .env.example
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```
