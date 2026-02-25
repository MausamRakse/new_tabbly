from fastapi import APIRouter
from .schemas import TriggerCallRequest
from .tabbly_client import tabbly_client


router = APIRouter(prefix="/calls", tags=["calls"])


@router.post("/trigger")
async def trigger_call(req: TriggerCallRequest):
    resp = await tabbly_client.trigger_call(
        called_to=req.called_to,
        call_from=req.call_from,
        custom_first_line=req.custom_first_line,
        custom_instruction=req.custom_instruction,
        called_by_account=req.called_by_account,
        custom_identifiers=req.custom_identifiers,
    )
    return resp

