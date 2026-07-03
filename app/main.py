from fastapi import FastAPI

from app.database import Base, engine
from app.routes import auth, assets, allocations

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Asset Management System")

app.include_router(auth.router)

app.include_router(assets.router)

app.include_router(allocations.router)


@app.get("/")
def root():
    return {"message": "Asset Management System API"}