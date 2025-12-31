"""
Point d'entrée principal de l'application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config.settings import settings
from utils.logging_config import setup_logging
from models import Base, engine
from api.routes import sensors, recommendations

# Configuration du logging
logger = setup_logging()

# Création de l'application
app = FastAPI(
    title=settings.APP_NAME,
    description="Backend FastAPI pour l'agriculture intelligente",
    version=settings.VERSION,
    docs_url="/docs" if settings.DEBUG else None,
    redoc_url="/redoc" if settings.DEBUG else None
)

# Middleware CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Événements
@app.on_event("startup")
async def startup_event():
    """Initialisation au démarrage"""
    logger.info(f"Starting {settings.APP_NAME} v{settings.VERSION}")
    Base.metadata.create_all(bind=engine)
    logger.info("Database initialized")

@app.on_event("shutdown")
async def shutdown_event():
    """Nettoyage à l'arrêt"""
    logger.info("Shutting down application")

# Routes
app.include_router(sensors.router, prefix=settings.API_V1_PREFIX)
app.include_router(recommendations.router, prefix=settings.API_V1_PREFIX)

# Health check
@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.VERSION
    }

@app.get("/health")
async def health_check():
    """Health check détaillé"""
    return {
        "status": "ok",
        "database": "connected",
        "timestamp": datetime.utcnow().isoformat()
    }