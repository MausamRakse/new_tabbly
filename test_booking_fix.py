
import asyncio
import os
from datetime import datetime, timedelta
from app.services_booking import book_consultation
from app.schemas import BookConsultationRequest
from app.config import settings

async def test_booking():
    print(f"Testing Calendly Booking with:")
    print(f"API Token: {settings.calendly_api_token[:10]}...")
    print(f"Event Type: {settings.calendly_event_type}")
    
    # Create a request for a time in the future (e.g., 5 days from now)
    # Note: Using a future date that is likely available.
    # Calendly API requires the slot to be actually available on the user's calendar.
    start_time = datetime.now() + timedelta(days=5)
    start_time = start_time.replace(hour=14, minute=0, second=0, microsecond=0)
    end_time = start_time + timedelta(minutes=30)
    
    req = BookConsultationRequest(
        full_name="Test User",
        email="mousamrakse+test@gmail.com", # Use a slightly more realistic email
        phone="+919770774461",
        preferred_date=start_time.strftime("%Y-%m-%d"),
        preferred_time=start_time.strftime("%H:%M"),
        service_interest="Consultation",
        slot_start=start_time,
        slot_end=end_time,
        time_zone="Asia/Kolkata"
    )
    
    try:
        result = await book_consultation(req)
        print("Success!")
        print(result)
    except Exception as e:
        print(f"Failed with error: {e}")
        if hasattr(e, 'response'):
             print(f"Response status: {e.response.status_code}")
             print(f"Response body: {e.response.text}")

if __name__ == "__main__":
    asyncio.run(test_booking())
