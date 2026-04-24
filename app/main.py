from fastapi import FastAPI
from app.routers.auth import router as auth_router
from app.routers.users import router as users_router
from app.routers.roles import router as role_router
from app.routers.categories import router as category_router
from app.routers.products   import router as product_router
from app.routers.product_images import router as product_image_router
from app.routers.cart import router as cart_router
from app.routers.orders import router as order_router
from app.routers.addresses import router as addresses_router
from app.routers.payments import router as payment_router


app = FastAPI(
    title="FastAPI E-Commerce RBAC API",
    version="1.0.0"
)


app.include_router(auth_router)
app.include_router(users_router)
app.include_router(role_router)
app.include_router(category_router)
app.include_router(product_router)
app.include_router(product_image_router)
app.include_router(cart_router)
app.include_router(order_router)
app.include_router(addresses_router)
app.include_router(payment_router)


@app.get("/")
def root():
    return {
        "message": "FastAPI E-Commerce Backend Running Successfully"
    }