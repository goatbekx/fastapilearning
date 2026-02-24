from typing import Annotated
from pydantic import BaseModel
from fastapi import FastAPI, Form, File, UploadFile

app = FastAPI()

@app.post("/file/")
async def create_file(file: Annotated[bytes | None, File(description="A file read as bytes")] = None):
    if not file:
        return {"message": "No file sent"}
    else:
        return {"file_size": f"{len(file)/1000000}MB"}

@app.post("/uploadfile/")
async def create_upload_file(file: Annotated[UploadFile | None, File(description="A file read as UploadFile")] = None):
    if not file:
        return {"message": "No upload file sent"}
    else:
        return {"filename": file.filename}


# For multiple files

@app.post("/files/")
async def create_files(files: Annotated[list[bytes], File(description="Multiple files as bytes")]):
    return {"filenames": [len(file)/1000000 for file in files]}

@app.post("/uploadfiles/")
async def upload_files(files: Annotated[list[UploadFile], File(description="Multiple files as bytes")]):
    return {"filenames": [file.filename for file in files]}