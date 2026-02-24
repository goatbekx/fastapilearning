from fastapi import Depends, FastAPI, HTTPException
from typing import Annotated

app = FastAPI()

# DEP A: The Database Connection
async def get_db_connection():
    db = "Database_Connection_Object"
    print("1. Connecting to Database...")
    try:
        yield db
    finally:
        print("7. Closing Database Connection.")
        # db.close()

# DEP B: The Transaction (Needs the Connection)
async def get_transaction(db: Annotated[str, Depends(get_db_connection)]):
    transaction = f"Transaction_for_{db}"
    print("  2. Starting SQL Transaction...")
    try:
        yield transaction
    finally:
        # We need the 'db' reference to commit/rollback the transaction
        print("    6. Committing/Rolling back Transaction.")

# DEP C: The Audit Logger (Needs the Transaction)
async def get_audit_logger(tx: Annotated[str, Depends(get_transaction)]):
    logger = f"Logger_using_{tx}"
    print("    3. Opening Audit Log entry...")
    try:
        yield logger
    finally:
        print("      5. Finalizing Audit Log entry.")

@app.get("/update-data")
async def update_data(logger: Annotated[str, Depends(get_audit_logger)]):
    print("      4. ENDPOINT: Updating user data in DB...")
    return {"status": "Success"}