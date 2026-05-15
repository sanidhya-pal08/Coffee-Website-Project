# ☕ Brewed Haven — Cafe Website

A full-stack cafe website with JWT authentication, built with React + FastAPI + SQLite.

---

## Project Structure

```
cafe-project/
├── backend/
│   ├── main.py              # FastAPI app (auth, menu, orders)
│   ├── requirements.txt     # Python dependencies
│   └── cafe.db              # SQLite DB (auto-created on first run)
│
└── frontend/
    ├── index.html
    ├── vite.config.js
    ├── package.json
    └── src/
        ├── App.jsx
        ├── index.jsx
        ├── context/
        │   ├── AuthContext.jsx   # JWT token management
        │   └── CartContext.jsx   # Shopping cart state
        ├── components/
        │   ├── Navbar.jsx
        │   └── Cart.jsx          # Slide-out cart drawer
        ├── pages/
        │   ├── Home.jsx
        │   ├── Menu.jsx
        │   ├── Auth.jsx          # Login + Register
        │   └── Orders.jsx
        └── styles/
            ├── global.css
            ├── Navbar.css
            ├── Home.css
            ├── Menu.css
            ├── Auth.css
            └── Cart.css
```

---

## Setup & Run

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

API will be live at: http://localhost:8000  
Docs at: http://localhost:8000/docs

### Frontend

```bash
cd frontend
npm install
npm run dev
```

App will be live at: http://localhost:3000

---

## Features

- **JWT Authentication** — Register, login, token stored in localStorage, auto-verified on load
- **Menu** — Fetched from backend, filterable by category
- **Cart** — Slide-out drawer, qty controls, persistent in session
- **Orders** — Place orders (requires login), view order history
- **Responsive** — Clean layout across screen sizes

## API Endpoints

| Method | Route | Auth | Description |
|--------|-------|------|-------------|
| POST | /auth/register | No | Register new user |
| POST | /auth/login | No | Login, get JWT |
| GET | /auth/me | Yes | Get current user |
| GET | /menu | No | Get all menu items |
| POST | /orders | Yes | Place an order |
| GET | /orders | Yes | Get user's orders |

## Tech Stack

- **Frontend**: React 18, React Router v6, Vite, plain CSS
- **Backend**: FastAPI, SQLite, PyJWT, bcrypt
- **Auth**: JWT Bearer tokens (24hr expiry)
