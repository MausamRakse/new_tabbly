from datetime import datetime
from typing import Literal, Optional
from pydantic import BaseModel, EmailStr, Field


class CreateAgentRequest(BaseModel):
    agent_name: str = "Mansa IT Consultant"
    voice_id: Optional[int] = None
    language: str = "en"
    greeting: str = (
        "Hello, this is the AI consultant from Mansa Infotech. How may I assist you today?"
    )


class TriggerCallRequest(BaseModel):
    called_to: str
    call_from: str
    custom_first_line: str = (
        "Hello, this is the AI consultant from Mansa Infotech."
    )
    custom_instruction: str = ""
    called_by_account: str = "api"
    custom_identifiers: str = ""


class LeadCore(BaseModel):
    full_name: str
    email: EmailStr
    phone: str
    preferred_date: str
    preferred_time: str
    time_zone: str
    service_interest: str
    budget_range: Optional[str] = None
    timeline: Optional[str] = None


class AvailabilityRequest(LeadCore):
    pass


class AvailabilitySlot(BaseModel):
    start: datetime
    end: datetime


class AvailabilityResponse(BaseModel):
    slots: list[AvailabilitySlot]


class BookConsultationRequest(LeadCore):
    slot_start: datetime
    slot_end: datetime


class EmailRequest(BaseModel):
    to: EmailStr
    subject: str
    body: str


class StoreLeadRequest(BaseModel):
    full_name: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    service_interest: Optional[str] = None
    budget_range: Optional[str] = None
    timeline: Optional[str] = None
    booking_status: Optional[
        Literal["booked", "pending", "declined", "not_interested"]
    ] = "pending"
    transcript: Optional[str] = None
    call_id: Optional[str] = None
    recording_url: Optional[str] = None


class TabblyContact(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None


class TabblyExtractedData(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    preferred_date: Optional[str] = None
    preferred_time: Optional[str] = None
    time_zone: Optional[str] = None
    service_interest: Optional[str] = None
    budget_range: Optional[str] = None
    timeline: Optional[str] = None
    slot_start: Optional[str] = None
    slot_end: Optional[str] = None


class TabblyWebhookEvent(BaseModel):
    event: str = Field(..., description="Tabbly event name, e.g. call.completed")
    call_id: Optional[str] = None
    outcome: Optional[str] = None
    transcript: Optional[str] = None
    recording_url: Optional[str] = None
    contact: Optional[TabblyContact] = None
    extracted_data: Optional[TabblyExtractedData] = None

