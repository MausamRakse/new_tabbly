from fastapi import APIRouter
from .schemas import CreateAgentRequest
from .tabbly_client import tabbly_client


router = APIRouter(prefix="/agents", tags=["agents"])


@router.post("/create")
async def create_agent(req: CreateAgentRequest):
    agent = await tabbly_client.ensure_mansa_agent(
        voice_id=req.voice_id, language=req.language
    )
    return agent

