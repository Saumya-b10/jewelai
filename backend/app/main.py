from fastapi import FastAPI
from app.routes import jewelry_routes, upload_routes

app = FastAPI(title="JewelAI Backend")


@app.get("/")
def home():
    return {"message": "JewelAI backend running"}


app.include_router(jewelry_routes.router)
app.include_router(upload_routes.router)