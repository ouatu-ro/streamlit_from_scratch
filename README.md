# Streamlit from Scratch

Streamlit is built on a fascinating idea: your data processing **and** data presentation can live in a single program.  
The official version is also… a bit slow. But it doesn’t have to be - this implementation is **stupid fast**.

This project is a minimal reimplementation, built for a video series I’m planning.  
If you’re interested, ⭐ star this repo or send me a message.

This project is split into two parts:

- **Backend** – FastAPI server that manages state and streams UI updates.
- **Frontend** – Web client for interacting with the backend in real time.

---

## 🚀 Development Setup

### 1. Start the Backend

From the project root:

```bash
cd backend
uv run uvicorn server:app --reload
```

- `--reload` enables auto-restart when you change backend code.
- Make sure you have [uv](https://github.com/astral-sh/uv) installed for dependency management.

The backend will start at **[http://127.0.0.1:8000](http://127.0.0.1:8000)**.

---

### 2. Start the Frontend

From the project root:

```bash
cd frontend
npm install   # first time only
npm start
```

- Opens the app in your browser (usually at **[http://localhost:3000](http://localhost:3000)**).
- Hot reload is enabled by default.

---

## 📂 Project Structure

```
backend/    # FastAPI server code
frontend/   # React/Vite/Next.js frontend code
```

---

## 🛠 Requirements

- [uv](https://github.com/astral-sh/uv) for Python dependencies
- Node.js (LTS version recommended) for the frontend
