from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import suggestions
from .cors import get_cors_config

app = FastAPI(title="Employee Suggestions API", version="1.0.0")

# Configure CORS
cors_config = get_cors_config()
app.add_middleware(CORSMiddleware, **cors_config)

# Include routers
app.include_router(suggestions.router, prefix="/api", tags=["suggestions"])

@app.get("/")
async def root():
    return {"message": "Employee Suggestions API", "version": "1.0.0"}
