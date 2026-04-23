from fastapi import FastAPI
from app.routers.auth import router as auth_router
from app.routers.users import router as users_router
from app.routers.roles import router as role_router



app = FastAPI(
    title="FastAPI E-Commerce RBAC API",
    version="1.0.0"
)


app.include_router(auth_router)
app.include_router(users_router)
app.include_router(role_router)


@app.get("/")
def root():
    return {
        "message": "FastAPI E-Commerce Backend Running Successfully"
    }