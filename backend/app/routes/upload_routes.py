from fastapi import APIRouter, UploadFile, File
import shutil
from app.services.ai_service import analyze_jewelry

router = APIRouter()


@router.post("/upload-image")
async def upload_image(file: UploadFile = File(...)):

    file_path = f"app/uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    analysis_result = analyze_jewelry(file_path)

    return {
        "filename": file.filename,
        "analysis": analysis_result
    }