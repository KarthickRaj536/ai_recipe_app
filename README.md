# 🍳 Servd - AI Recipes & Pantry Management Platform

[![Next.js](https://img.shields.io/badge/Next.js-15%20%2F%2016-black?style=for-the-badge&logo=next.js)](https://nextjs.org/)
[![Strapi](https://img.shields.io/badge/Strapi-v5-blueviolet?style=for-the-badge&logo=strapi)](https://strapi.io/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-v4-06B6D4?style=for-the-badge&logo=tailwindcss)](https://tailwindcss.com/)
[![Clerk](https://img.shields.io/badge/Clerk-Auth-6C47FF?style=for-the-badge&logo=clerk)](https://clerk.com/)
[![Arcjet](https://img.shields.io/badge/Arcjet-Security-000000?style=for-the-badge)](https://arcjet.com/)
[![Gemini](https://img.shields.io/badge/Google_Gemini-AI-orange?style=for-the-badge&logo=google-gemini)](https://deepmind.google/technologies/gemini/)

**Servd** is a premium, AI-powered recipe discovery and smart pantry management application. Using Google's state-of-the-art **Gemini 3.1 Flash Lite** model, Servd allows you to snap a photo of your fridge, identify your ingredients, and instantly generate delicious, tailored recipes. Keep track of what you have, save your favorite recipes, export them as premium PDFs, and experience next-level cooking.

---

## ✨ Features

### 🥘 Smart Pantry Management
*   **Pantry Image Scanner:** Upload or snap a photo of your fridge/pantry to automatically detect and extract ingredients using **Gemini Vision**.
*   **Manual Control:** Easily add, edit, or remove ingredients with custom quantities.
*   **Smart Suggestions:** Discover recipes you can cook instantly using your current pantry stock.

### 🤖 AI Recipe Generation
*   **Personal Chef in Your Pocket:** Generate detailed, step-by-step recipes on demand via **Gemini 3.1 Flash Lite**.
*   **Visual Enhancements:** Dynamic recipe imagery integration via the **Unsplash API**.
*   **Detailed Information:** Complete nutrition estimates (calories, protein, fat, carbs), cooking tips, prep times, and dietary substitutions.

### 💳 Premium Subscriptions & Billing
*   **Tiered Access:** Experience different levels of access with **Free** and **Pro** subscriptions managed securely.
*   **Arcjet Protections:** Advanced rate limiting, WAF (Web Application Firewall), and bot protection configured out-of-the-box.

### 📄 Export & Bookmarks
*   **PDF Export:** Download premium-styled recipe PDFs on demand to keep in your physical kitchen or share with friends.
*   **Bookmarks:** Save your favorite generated recipes directly to your personal collection.

---

## 🛠️ Architecture & Tech Stack

Servd is built as a monorepo consisting of a modern Next.js client and a headless Strapi CMS server:

*   **Frontend (`/frontend`):**
    *   **Framework:** Next.js 16 (React 19)
    *   **Styling:** Tailwind CSS v4, Shadcn/UI, Lucide Icons, and Sonner (for beautiful micro-interactions and alerts)
    *   **Authentication:** Clerk Auth (with Neobrutalism theme)
    *   **AI Integration:** `@google/generative-ai`
    *   **Security & Shielding:** Arcjet Next SDK (WAF Shield, Bot Detection, and Token-Bucket Rate Limiting)
    *   **PDF Generation:** `@react-pdf/renderer`

*   **Backend (`/backend`):**
    *   **Framework:** Strapi v5 Headless CMS (Node.js engine `>=20.0.0`)
    *   **Database:** SQLite (default/development) or PostgreSQL/MySQL (production ready via `pg` driver)
    *   **Content Types:**
        *   `pantry-item` (Linked to specific owners)
        *   `recipe` (Publicly generated recipes)
        *   `saved-recipe` (Relations linking users to recipes with saved dates)

---

## 🚀 Getting Started

### Prerequisites

*   Node.js (version 20.x or higher)
*   npm or yarn
*   A Google AI Studio Key (Gemini API)
*   A Clerk Account (for Auth)
*   An Arcjet Account (for Rate-Limiting & Security)
*   An Unsplash Developer Account (Optional - for recipe images)

---

### 1. Setup Backend (`/backend`)

1.  Navigate to the backend directory:
    ```bash
    cd backend
    ```
2.  Install dependencies:
    ```bash
    npm install
    ```
3.  Configure your environment variables. Copy the example file and modify as needed:
    ```bash
    cp .env.example .env
    ```
    Configure the following values in your `.env`:
    ```env
    HOST=0.0.0.0
    PORT=1337
    APP_KEYS="your_random_keys"
    API_TOKEN_SALT="your_random_salt"
    ADMIN_JWT_SECRET="your_random_secret"
    TRANSFER_TOKEN_SALT="your_random_salt"
    JWT_SECRET="your_random_secret"
    ```
4.  Start the Strapi development server:
    ```bash
    npm run dev
    ```
    Open `http://localhost:1337/admin` to set up your administrator account and obtain your **Strapi API Token**.

> [!TIP]
> Make sure to configure the `Authenticated` and `Public` role permissions in the Strapi Admin Panel (`Settings` > `Roles` > `Authenticated` / `Public`) to allow necessary actions on your Content Types: `pantry-item`, `recipe`, and `saved-recipe`.

---

### 2. Setup Frontend (`/frontend`)

1.  Navigate to the frontend directory:
    ```bash
    cd ../frontend
    ```
2.  Install dependencies:
    ```bash
    npm install
    ```
3.  Create a `.env.local` file in the `frontend` root:
    ```env
    # Server Connections
    NEXT_PUBLIC_STRAPI_URL=http://localhost:1337
    STRAPI_API_TOKEN=your_strapi_api_token_here

    # Clerk Authentication
    NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=pk_test_...
    CLERK_SECRET_KEY=sk_test_...
    NEXT_PUBLIC_CLERK_SIGN_IN_URL=/sign-in
    NEXT_PUBLIC_CLERK_SIGN_UP_URL=/sign-up

    # Google Gemini AI
    GEMINI_API_KEY=your_gemini_api_key_here

    # Security & Protection
    ARCJET_KEY=ajkey_...

    # Optional Image Integrations
    UNSPLASH_ACCESS_KEY=your_unsplash_access_key_here
    ```
4.  Start the Next.js development server:
    ```bash
    npm run dev
    ```
    Your frontend will be running at `http://localhost:3000`.

---

## 🔒 Security & Limits

Servd implements robust security rules in the middleware (`proxy.js`):
*   **WAF (Web Application Firewall):** Blocks SQL Injection, XSS, and common exploit attempts.
*   **Bot Detection:** Allows legitimate search engines and link preview generators while blocking suspicious scraping bots.
*   **Token Bucket Rate Limiting:**
    *   **Free Tier:** Limited to 10 Pantry Scans and 5 AI Meal Recommendations per 30 days.
    *   **Pro Tier:** Allows up to 1000 requests per day.

---

## 📁 Repository Structure

```
├── backend/                # Strapi CMS (Backend)
│   ├── config/             # Database and server configuration
│   ├── src/                # Content-type schemas, controllers, and APIs
│   └── package.json        # Backend dependencies and scripts
│
├── frontend/               # Next.js Client (Frontend)
│   ├── actions/            # Server actions interfacing with Strapi and Gemini
│   ├── app/                # Next.js App Router (pages and layouts)
│   ├── components/         # Reusable UI components & Modals
│   ├── lib/                # Configuration and utility modules
│   └── package.json        # Frontend dependencies and scripts
└── README.md               # Main repository documentation (this file)
```

---

## 🤝 Contributing

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

*Made with 💗 by RoadsideCoder*
