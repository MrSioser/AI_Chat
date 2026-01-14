Це клієнт-серверний застосунок для спілкування з AI, побудований на **FastAPI**, **MongoDB** та **OpenAI API**, з графічним клієнтом на **CustomTkinter**.

Проєкт реалізує:
- збереження чат-сесій у БД
- історію повідомлень
- підрахунок вартості токенів OpenAI
- асинхронну взаємодію backend ↔ OpenAI ↔ MongoDB

---

## 📁 Структура проєкту

.
├── app/
│   ├── main.py
│   ├── routes.py
│   ├── database.py
│   ├── schemas.py
│   └── services.py
│
├── client_app.py
├── .env
├── requirements.txt
├── .gitignore
└── README.md

---

## ⚙️ Використані технології

### Backend
- FastAPI
- MongoDB
- Motor (async driver)
- Pydantic
- OpenAI API

### Client
- CustomTkinter
- Requests

---

## 🔐 Конфігурація (.env)

MONGO_URL=mongodb://localhost:27017/
DB_NAME=ai_chat_db

OPENAI_MODEL=gpt-4o-mini
OPENAI_API_KEY=your_openai_api_key_here

---

## 📦 Встановлення залежностей

python -m venv venv
source venv/bin/activate  # Linux / macOS
venv\Scripts\activate   # Windows

pip install -r requirements.txt

---

## 🚀 Запуск backend

uvicorn app.main:app --reload

---

## 🖥 Запуск клієнта

python client_app.py

---

## 🔄 Як працює система

Client → FastAPI → MongoDB → OpenAI → MongoDB → Client

---

## 💰 Підрахунок вартості

Вартість обчислюється на основі токенів prompt/completion відповідно до тарифів OpenAI.

---

## 📌 Особливості

- MongoDB `_id` створюється БД
- Асинхронна архітектура
- Чітке розділення відповідальностей

