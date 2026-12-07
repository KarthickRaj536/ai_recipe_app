# 🍳 Servd

[🚀 Visit Servd](https://ai-recipe-app-orcin.vercel.app)

AI-powered recipe discovery and pantry management built with Next.js, FastAPI, Clerk, and Gemini.

[![Next.js](https://img.shields.io/badge/Next.js-16-black?style=for-the-badge&logo=next.js)](https://nextjs.org/)
[![React](https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react)](https://react.dev/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-v4-06B6D4?style=for-the-badge&logo=tailwindcss)](https://tailwindcss.com/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Clerk](https://img.shields.io/badge/Clerk-Auth-6C47FF?style=for-the-badge&logo=clerk)](https://clerk.com/)
[![Arcjet](https://img.shields.io/badge/Arcjet-Security-000000?style=for-the-badge)](https://arcjet.com/)
[![Gemini](https://img.shields.io/badge/Google_Gemini-AI-orange?style=for-the-badge&logo=google-gemini)](https://ai.google.dev/)

Servd helps users turn their pantry into meals. Users can scan ingredients, track what they have, discover recipes that match their stock, save favorites, and upgrade to premium features powered by AI.

---

## ✨ Features

- Smart pantry tracking with manual add/edit/remove flows
- AI ingredient detection using Gemini
- Recipe suggestions from current pantry inventory
- Saved recipe collection with user-specific favorites
- Premium/free subscription logic with Clerk and custom gating
- Recipe PDF export workflow
- Secure request handling with Arcjet protection
- Modern responsive UI built with Next.js and Tailwind

---

## 🧩 Tech Stack

### Frontend
- Next.js 16
- React 19
- Tailwind CSS v4
- Shadcn-style UI primitives
- Clerk Auth
- Arcjet Next SDK
- Google Generative AI SDK
- React PDF / PDF export support

### Backend
- FastAPI in the `backend_fastapi/` folder
- SQLAlchemy + PostgreSQL/SQLite-ready database layer
- REST API for pantry, recipes, and user flows
- Clerk user identity integration

### Additional Services
- Gemini API for AI recipe generation and ingredient extraction
- Unsplash API for recipe imagery
- Sonner for toast notifications
- Lucide React for icons

---

## 🏗️ Project Structure

```bash
.
├── backend_fastapi/          # FastAPI backend service
│   ├── app/
│   ├── tests/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── requirements.txt
│   └── migrate.py
│
├── frontend/                 # Next.js application
│   ├── app/
│   ├── components/
│   ├── actions/
│   ├── lib/
│   ├── hooks/
│   └── package.json
│
├── API_MAPPING.md
├── DATABASE_MIGRATION.md
├── DEPLOYMENT.md
├── STRAPI_MIGRATION_ANALYSIS.md
├── README.md
└── LICENSE
```

---

## 🚀 Getting Started

### Prerequisites

- Node.js 20+
- npm
- Python 3.11+
- A Clerk account and Clerk keys
- A Google Gemini API key
- A database for FastAPI (Postgres/Neon or local SQLite)
- An Arcjet key for request protection
- An Unsplash key only if you want recipe image fallback images

### 1) Install backend dependencies

```bash
cd backend_fastapi
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create the backend env file at [backend_fastapi/.env](backend_fastapi/.env) with the FastAPI config:

```env
# FastAPI Server Configuration
HOST=0.0.0.0
PORT=8000

# Shared auth token used by the frontend when calling FastAPI
API_TOKEN=your_shared_api_token_here

# Database configuration
DATABASE_CLIENT=postgres
DATABASE_HOST=your_db_host
DATABASE_PORT=5432
DATABASE_NAME=your_database_name
DATABASE_USERNAME=your_db_user
DATABASE_PASSWORD=your_db_password
DATABASE_SSL=true

# CORS
CORS_ORIGINS=["http://localhost:3000","http://127.0.0.1:3000"]
```

Important: the same `API_TOKEN` value must be copied into the frontend env file so the browser and backend agree on the shared secret.

Then run the FastAPI app:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:

```bash
http://localhost:8000
```

### 2) Install frontend dependencies

```bash
cd ../frontend
npm install
```

Create the frontend env file at [frontend/.env.local](frontend/.env.local):

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
API_TOKEN=your_shared_api_token_here

NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=your_clerk_publishable_key
CLERK_SECRET_KEY=your_clerk_secret_key
NEXT_PUBLIC_CLERK_SIGN_IN_URL=/sign-in
NEXT_PUBLIC_CLERK_SIGN_UP_URL=/sign-up

GEMINI_API_KEY=your_gemini_api_key
ARCJET_KEY=your_arcjet_key
UNSPLASH_ACCESS_KEY=your_unsplash_key
```

Then run:

```bash
npm run dev
```

The app should be available at:

```bash
http://localhost:3000
```

---

## 🔒 Authentication & Security

Servd uses Clerk for authentication and Arcjet for request protection. This includes:

- signed-in user checks
- protected route enforcement
- bot detection
- WAF-style protections
- subscription awareness for premium access

---

## 📌 Notes

This project now uses FastAPI as the primary backend service for pantry, recipe, and user APIs. The Next.js frontend communicates directly with the FastAPI service, and the legacy Strapi setup is no longer the active backend.

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to your branch
5. Open a pull request

---

## 📄 License

This project is licensed under the MIT License.

---

Made with ❤️ for smarter cooking and less food waste.
