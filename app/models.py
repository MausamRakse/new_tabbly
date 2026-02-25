from sqlalchemy import Column, Integer, String, Text, JSON
from .database import Base


class Lead(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=True, index=True)
    phone = Column(String(64), nullable=True, index=True)
    service_interest = Column(String(255), nullable=True)
    budget_range = Column(String(255), nullable=True)
    timeline = Column(String(255), nullable=True)
    booking_status = Column(
        String(32), nullable=False, default="pending"
    )  # booked | pending | declined | not_interested
    calendly_event = Column(JSON, nullable=True)
    transcript = Column(Text, nullable=True)
    call_id = Column(String(255), nullable=True, index=True)
    recording_url = Column(String(512), nullable=True)

