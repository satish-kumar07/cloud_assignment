from fastapi import FastAPI, UploadFile, File, HTTPException
from .utils import upload_file_to_s3
import uuid

app = FastAPI()

@app.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    # Validation (Size & Type)
    if file.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(400, "Only JPEG/PNG allowed")
    
    # Generate unique name to prevent overwriting
    ext = file.filename.split(".")[-1]
    unique_name = f"{uuid.uuid4()}.{ext}"

    try:
        # Upload to S3
        url = upload_file_to_s3(file.file, unique_name)
        return {"message": "Upload successful", "url": url}
    except Exception as e:
        raise HTTPException(500, f"S3 Upload has failed: {str(e)}")
