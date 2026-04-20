from fastapi import FastAPI


app = FastAPI(
    title="FastAPI E-Commerce RBAC API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "FastAPI E-Commerce Backend Running Successfully"
    }