import os
from dotenv import load_dotenv
from fastapi import FastAPI
from app.db.config import Base, engine
from app.api.router import router

load_dotenv()

app = FastAPI(title="Practice FastAPI")

Base.metadata.create_all(bind=engine)

app.include_router(router)


if __name__ == "__main__":
    import uvicorn

    PORT = int(os.getenv("PORT", 8000))

    uvicorn.run(app="main:app", host="127.0.0.1", port=PORT, reload=True)
