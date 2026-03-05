from fastapi import FastAPI
from app.routes import jewelry_routes

app = FastAPI(title="JewelAI Backend")

app.include_router(jewelry_routes.router)