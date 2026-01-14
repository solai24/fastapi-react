# 🚀 FastAPI + ReactJS Full Stack Application

A full-stack web application built with **FastAPI** as the backend and **ReactJS** as the frontend.  
Includes authentication (Register, Login, Logout, Forgot Password, Reset Password) and a clean project structure.

---

## 📌 Tech Stack

### Backend (FastAPI)
- Python 3.10+
- FastAPI
- SQLAlchemy
- Pydantic
- JWT Authentication
- Passlib (bcrypt)
- SQLite / PostgreSQL / MySQL

### Frontend (ReactJS)
- React (Vite / CRA)
- React Router
- Axios
- JavaScript (ES6+)
- CSS / Tailwind (optional)

---

## 📂 Project Structure

```
project-root/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   ├── components/
│   │   ├── services/
│   │   └── App.jsx
│   ├── package.json
│   └── .env
│
├── .gitignore
└── README.md
```

---

## ⚙️ Backend Setup (FastAPI)

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API Docs: http://localhost:8000/docs

---

## ⚙️ Frontend Setup (ReactJS)

```bash
cd frontend
npm install
npm run dev
```

App runs at: http://localhost:5173

---

## 🔐 Authentication Features

- Register
- Login
- Logout
- Forgot Password
- Reset Password
- JWT Authentication

---

## 🌍 Environment Variables

### Backend
```env
SECRET_KEY=your_secret_key
DATABASE_URL=sqlite:///./app.db
```

### Frontend
```env
VITE_API_BASE_URL=http://localhost:8000
```

---

## 👨‍💻 Author

Solaiman Shaikh  
Kolkata, India

---

## 📄 License

MIT License
