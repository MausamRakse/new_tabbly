from sqlalchemy.orm import Session
from typing import Optional
from .models import Lead
from .schemas import StoreLeadRequest


def store_lead(db: Session, payload: StoreLeadRequest, *, calendly_event: Optional[dict] = None) -> Lead:
    lead = Lead(
        full_name=payload.full_name,
        email=payload.email,
        phone=payload.phone,
        service_interest=payload.service_interest,
        budget_range=payload.budget_range,
        timeline=payload.timeline,
        booking_status=payload.booking_status or "pending",
        transcript=payload.transcript,
        call_id=payload.call_id,
        recording_url=payload.recording_url,
        calendly_event=calendly_event,
    )
    db.add(lead)
    db.commit()
    db.refresh(lead)
    return lead

