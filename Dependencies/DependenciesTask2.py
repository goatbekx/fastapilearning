from typing import Annotated, Any

from fastapi import Depends, FastAPI, HTTPException, Header

app = FastAPI()
XPermitID = "LIBRARY-PASS"

def DBSession():
    pass

async def get_db():
    db = DBSession()
    print("DB created")
    try:
        yield db
    finally:
        db.close()

async def verify_entry_permit(permit_id: Annotated[str, Header(max_length=50)]):
    if permit_id != XPermitID:
        raise HTTPException(status_code=403, detail="Nice try, but the key is different")
    
async def get_book_session(db: Annotated[Any, Depends(get_db)]):
    transaction = f"Transaction_for_{db}"
    try: 
        yield "Book_Data_Stream"
    finally:
        print("Closing book stream and syncing with DB.")

@app.get("/books/{book_id}/", dependencies=[Depends(verify_entry_permit)])
async def get_book(book_id: int, book_data: Annotated[str, Depends(get_book_session)]):
    return {"status": "Reading", "data": book_data}