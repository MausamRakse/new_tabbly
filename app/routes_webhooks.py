from fastapi import APIRouter, Depends, Header, Request, HTTPException
from typing import Optional
from sqlalchemy.orm import Session
from .config import settings
from .database import get_db
from .schemas import TabblyWebhookEvent, StoreLeadRequest
from .services_lead import store_lead


router = APIRouter(prefix="/webhooks", tags=["webhooks"])


@router.post("/tabbly")
async def handle_tabbly_webhook(
    event: TabblyWebhookEvent,
    db: Session = Depends(get_db),
    x_webhook_secret: Optional[str] = Header(default=None, alias="x-webhook-secret"),
):
    if settings.webhook_secret and x_webhook_secret != settings.webhook_secret:
        raise HTTPException(status_code=401, detail="Invalid webhook secret")

    if event.event == "call.completed":
        data = event.extracted_data or {}
        contact = event.contact or {}
        payload = StoreLeadRequest(
            full_name=data.full_name or contact.name or "Unknown",
            email=data.email or contact.email,
            phone=data.phone or contact.phone,
            service_interest=data.service_interest,
            budget_range=data.budget_range,
            timeline=data.timeline,
            booking_status="booked"
            if (event.outcome or "").lower() == "appointment_scheduled"
            else "pending",
            transcript=event.transcript,
            call_id=event.call_id,
            recording_url=event.recording_url,
        )
        lead = store_lead(db, payload)
        return {"success": True, "lead_id": lead.id}

    # Other events can be handled as needed
    return {"success": True, "ignored": True}

