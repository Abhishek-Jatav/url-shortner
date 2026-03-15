from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

from app.infrastructure.database.mongo import connect_to_mongo, close_mongo_connection
from app.interfaces.api.link_routes import router as link_router
from app.interfaces.api.analytics_routes import router as analytics_router
from app.interfaces.api.links_routes import router as links_router
from app.interfaces.api.redirect_routes import router as redirect_router


app = FastAPI(
    title="URL Shortener API",
    version="1.0.0"
)

# CORS configuration
frontend_urls = os.getenv("FRONTEND_URLS", "")
origins = [url.strip() for url in frontend_urls.split(",") if url]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ROUTERS (ORDER MATTERS)
app.include_router(link_router)
app.include_router(links_router)
app.include_router(analytics_router)

# redirect must ALWAYS be last
app.include_router(redirect_router)


@app.on_event("startup")
async def startup():
    await connect_to_mongo()


@app.on_event("shutdown")
async def shutdown():
    await close_mongo_connection()


@app.get("/")
def root():
    return {"message": "URL Shortener API running"}