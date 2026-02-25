from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .database import Base, engine
from . import routes_agents, routes_calls, routes_tools, routes_webhooks


Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(routes_agents.router, prefix="/api")
app.include_router(routes_calls.router, prefix="/api")
app.include_router(routes_tools.router, prefix="/api")
app.include_router(routes_webhooks.router, prefix="/api")


@app.get("/health")
async def health():
    return {"status": "ok"}

