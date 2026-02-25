from datetime import datetime, timedelta
from dateutil import parser as date_parser
import httpx
from .config import settings
from .schemas import AvailabilityRequest, AvailabilitySlot, BookConsultationRequest


CALENDLY_API_BASE = "https://api.calendly.com"


async def check_availability(req: AvailabilityRequest) -> list[AvailabilitySlot]:
    """
    For simplicity, we assume a 30-minute slot around the requested time.
    In production, you would call Calendly's availability API and map real slots.
    """
    # Parse into a concrete datetime in caller's timezone string (kept as naive here)
    requested = date_parser.parse(f"{req.preferred_date} {req.preferred_time}")
    start = requested
    end = requested + timedelta(minutes=30)
    return [AvailabilitySlot(start=start, end=end)]


async def book_consultation(req: BookConsultationRequest) -> dict:
    if settings.calendar_provider != "calendly":
        raise RuntimeError("Only Calendly provider is implemented in this template.")

    if not settings.calendly_api_token or not settings.calendly_event_type:
        raise RuntimeError("Calendly environment variables not fully configured.")

    payload = {
        "event_type": settings.calendly_event_type,
        "start_time": req.slot_start.isoformat(),
        "invitee": {
            "email": req.email,
            "name": req.full_name,
            "timezone": req.time_zone,
        },
        "questions_and_answers": [
            {"question": "Service Interest", "answer": str(req.service_interest), "position": 0},
            {"question": "Budget Range", "answer": str(req.budget_range or "Not specified"), "position": 1},
            {"question": "Timeline", "answer": str(req.timeline or "Not specified"), "position": 2},
        ],
    }

    async with httpx.AsyncClient(timeout=15.0) as client:
        resp = await client.post(
            f"{CALENDLY_API_BASE}/invitees",
            json=payload,
            headers={
                "Authorization": f"Bearer {settings.calendly_api_token}",
                "Content-Type": "application/json",
            },
        )
        if resp.status_code != 201:
            print(f"Calendly error: {resp.status_code} - {resp.text}")
        resp.raise_for_status()
        return resp.json()

