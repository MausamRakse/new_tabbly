from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .database import get_db
from .schemas import (
    AvailabilityRequest,
    BookConsultationRequest,
    EmailRequest,
    StoreLeadRequest,
)
from . import services_booking
from .services_email import send_confirmation_email
from .services_lead import store_lead


router = APIRouter(prefix="/tools", tags=["tools"])


@router.post("/check_availability")
async def check_availability(req: AvailabilityRequest):
    slots = await services_booking.check_availability(req)
    return {"success": True, "availability": [s.model_dump() for s in slots]}


@router.post("/book_consultation")
async def book_consultation(req: BookConsultationRequest, db: Session = Depends(get_db)):
    calendly_event = await services_booking.book_consultation(req)
    lead = store_lead(
        db,
        StoreLeadRequest(
            full_name=req.full_name,
            email=req.email,
            phone=req.phone,
            service_interest=req.service_interest,
            budget_range=req.budget_range,
            timeline=req.timeline,
            booking_status="booked",
        ),
        calendly_event=calendly_event,
    )
    return {"success": True, "booking": {"lead_id": lead.id, "calendly": calendly_event}}


@router.post("/send_confirmation_email")
async def send_email(req: EmailRequest):
    await send_confirmation_email(req.to, req.subject, req.body)
    return {"success": True}


@router.post("/store_lead_data")
async def store_lead_data(req: StoreLeadRequest, db: Session = Depends(get_db)):
    lead = store_lead(db, req)
    return {"success": True, "lead_id": lead.id}

