from fastapi import FastAPI
from app.database import db
from app.routes import router

app = FastAPI()
app.include_router(router)

@app.get("/")
async def health_check():
    try:
        await db.command("ping")
        return {
            "status": "ok", 
            "database": "Connected"
        }
    except Exception as e:
        return {
            "status": "error", 
            "database": "Connection failed", 
            "details": str(e)
        }