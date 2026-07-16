from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.dashboard.routes import router as dashboard_router
from app.auth.routes import router as auth_router
from app.ebooks.routes import router as ebook_router
from app.sales.routes import router as sales_router
from app.landing.routes import router as landing_router

app = FastAPI(title="AI Ebook Seller")

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(auth_router)
app.include_router(dashboard_router)
app.include_router(ebook_router)
app.include_router(sales_router)
app.include_router(landing_router)

@app.get("/")
def home():
    return {
        "message": "Sistema AI Ebook Seller funcionando."
    }

from app.database import Base, engine

import app.models

Base.metadata.create_all(bind=engine)