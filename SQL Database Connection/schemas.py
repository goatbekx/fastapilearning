from sqlmodel import Field, SQLModel

# 1. THE SHARED FIELDS (No ID, No Secrets)
class TokenBase(SQLModel):
    name: str = Field(index=True)  
    description: str | None = None

# 2. THE DATABASE TABLE (The "Hidden" Truth)
class Token(TokenBase, table=True):
    id: int | None = Field(default=None, primary_key=True)

# 4. THE "OUTPUT" MODEL (What the user sees)
class TokenPublic(TokenBase):
    id: int

# 4. THE "INPUT" MODEL (What the user sends)
class TokenCreate(TokenBase):
    max_supply: int
    liqiudity: int

# 5. THE "UPDATE" MODEL (Make everything optional)
class TokenUpdate(TokenBase):
    name: str | None = None
    description: str | None = None

