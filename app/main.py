from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
import os
import uuid
import json

from app.db import engine, get_db
from app.models import Base, Log
from app.schemas import LogRequest

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/log")
async def create_log(
    score: float = Form(...),
    output_data: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    output_dict = json.loads(output_data)
    # 1. create folder for images
    os.makedirs("images", exist_ok=True)

    # 2. generate unique filename
    file_id = str(uuid.uuid4())
    file_path = f"images/{file_id}.jpg"

    # 3. save image locally
    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    # 4. store in DB
    log = Log(
        input_image_path=file_path,
        output_data=output_dict,
        score=score
    )

    db.add(log)
    db.commit()
    db.refresh(log)

    return {
        "status": "success",
        "id": log.id
    }

@app.get("/logs")

def get_logs(db: Session = Depends(get_db)):
    return db.query(Log).all()

@app.get("/logs/{log_id}")
def get_log(log_id: int, db: Session = Depends(get_db)):
    log = db.query(Log).filter(Log.id == log_id).first()

    if not log:
        raise HTTPException(status_code=404, detail="Log not found")
    return log


@app.delete("/logs/{log_id}")
def delete_log(log_id: int, db: Session = Depends(get_db)):
    log = db.query(Log).filter(Log.id == log_id).first()

    if not log:
        raise HTTPException(status_code=404, detail="Log not found")

    db.delete(log)
    db.commit()

    return {"status": "deleted", "id": log_id}