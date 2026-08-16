# API Endpoint Mapping Guide

This document maps all REST API endpoints migrated from **Strapi v5** to **Python FastAPI**.

| HTTP Method | Strapi v5 Endpoint | FastAPI Endpoint | Next.js Consumer File | Description |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/users?filters[clerkId][$eq]=:id` | `/api/users?filters[clerkId][$eq]=:id` | [`lib/checkUser.js`](file:///Users/karthick/Desktop/Projects/ai_recipe_app/frontend/lib/checkUser.js) | Resolves user by Clerk ID |
| `PUT` | `/api/users/:id` | `/api/users/:id` | [`lib/checkUser.js`](file:///Users/karthick/Desktop/Projects/ai_recipe_app/frontend/lib/checkUser.js) | Updates user subscription tier |
| `GET` | `/api/users-permissions/roles` | `/api/users-permissions/roles` | [`lib/checkUser.js`](file:///Users/karthick/Desktop/Projects/ai_recipe_app/frontend/lib/checkUser.js) | Returns authenticated role metadata |
| `POST` | `/api/users` | `/api/users` | [`lib/checkUser.js`](file:///Users/karthick/Desktop/Projects/ai_recipe_app/frontend/lib/checkUser.js) | Registers new Clerk user in DB |
| `GET` | `/api/pantry-items?filters[owner][id][$eq]=:id&sort=createdAt:desc` | `/api/pantry-items` | [`actions/pantry.actions.js`](file:///Users/karthick/Desktop/Projects/ai_recipe_app/frontend/actions/pantry.actions.js) | Fetches user's pantry items |
| `POST` | `/api/pantry-items` | `/api/pantry-items` | [`actions/pantry.actions.js`](file:///Users/karthick/Desktop/Projects/ai_recipe_app/frontend/actions/pantry.actions.js) | Creates pantry item |
| `PUT` | `/api/pantry-items/:id` | `/api/pantry-items/:id` | [`actions/pantry.actions.js`](file:///Users/karthick/Desktop/Projects/ai_recipe_app/frontend/actions/pantry.actions.js) | Updates pantry item |
| `DELETE` | `/api/pantry-items/:id` | `/api/pantry-items/:id` | [`actions/pantry.actions.js`](file:///Users/karthick/Desktop/Projects/ai_recipe_app/frontend/actions/pantry.actions.js) | Removes item from pantry |
| `GET` | `/api/recipes?filters[title][$eqi]=:title&populate=*` | `/api/recipes` | [`actions/recipe.actions.js`](file:///Users/karthick/Desktop/Projects/ai_recipe_app/frontend/actions/recipe.actions.js) | Case-insensitive title search |
| `POST` | `/api/recipes` | `/api/recipes` | [`actions/recipe.actions.js`](file:///Users/karthick/Desktop/Projects/ai_recipe_app/frontend/actions/recipe.actions.js) | Saves AI-generated recipe |
| `GET` | `/api/saved-recipes?filters[user][id][$eq]=:uid&filters[recipe][id][$eq]=:rid` | `/api/saved-recipes` | [`actions/recipe.actions.js`](file:///Users/karthick/Desktop/Projects/ai_recipe_app/frontend/actions/recipe.actions.js) | Checks if recipe is saved |
| `POST` | `/api/saved-recipes` | `/api/saved-recipes` | [`actions/recipe.actions.js`](file:///Users/karthick/Desktop/Projects/ai_recipe_app/frontend/actions/recipe.actions.js) | Bookmarks recipe for user |
| `DELETE` | `/api/saved-recipes/:id` | `/api/saved-recipes/:id` | [`actions/recipe.actions.js`](file:///Users/karthick/Desktop/Projects/ai_recipe_app/frontend/actions/recipe.actions.js) | Unbookmarks recipe |
| `GET` | `/api/saved-recipes?filters[user][id][$eq]=:uid&populate[recipe][populate]=*` | `/api/saved-recipes` | [`actions/recipe.actions.js`](file:///Users/karthick/Desktop/Projects/ai_recipe_app/frontend/actions/recipe.actions.js) | Fetches saved recipes list |
