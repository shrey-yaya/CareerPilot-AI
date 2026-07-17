from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import settings

app = FastAPI(
    title="CareerPilot AI API",
    description="Backend services for CareerPilot AI including resume parsing and career path recommendations.",
    version="1.0.0",
)

# Configure CORS Middleware using settings
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root Endpoint
@app.get("/")
def read_root():
    """Welcome endpoint for CareerPilot AI API."""
    return {"message": "CareerPilot AI Backend Running"}

# Health Check Endpoint
@app.get("/health")
def health_check():
    """Health check endpoint to monitor application status."""
    return {"status": "healthy"}
