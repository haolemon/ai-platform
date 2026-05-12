from fastapi import FastAPI
from app.api.v1.router import router as api_router
from app.models.base import Base
from app.db.session import engine


Base.metadata.create_all(bind=engine)
app = FastAPI(title="AI Platform")

app.include_router(api_router, prefix="/api/v1")


@app.get("/")
def root():
    return {"message": "Hello AI Platform"}