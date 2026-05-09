from fastapi import FastAPI
import uvicorn
from fastapi import FastAPI
from contextlib import asynccontextmanager

# Imports
from db.database import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    client = await init_db()
    yield
    client.close()
    print("Connexion MongoDB fermée proprement")

app = FastAPI(
    title="FastAPI + Beanie + PyMongo (structure propre)",
    lifespan=lifespan
)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI!"}

def main():
    uvicorn.run(app, host="127.0.0.1", port=8000)

if __name__ == "__main__":
    main()
