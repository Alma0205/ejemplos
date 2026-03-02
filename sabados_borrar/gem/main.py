from fastapi import FastAPI
from app.api.v1.endpoints.age_routes import router as age_router
from app.api.v1.endpoints.greeting_routes import router as greeting_router

app = FastAPI(title="Clean API with Pandas", version="1.0.0")

# Registro de rutas (Templates/Pages)
app.include_router(age_router, prefix="/api/v1", tags=["Age"])
app.include_router(greeting_router, prefix="/api/v1", tags=["Greetings"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
