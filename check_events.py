
import httpx
import os
import asyncio
from dotenv import load_dotenv

load_dotenv()

async def check_past_events():
    token = os.getenv("CALENDLY_API_TOKEN")
    user_uri = "https://api.calendly.com/users/7a7586bd-80e1-4fd3-9822-dae76aa12e4c"
    
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            "https://api.calendly.com/scheduled_events",
            params={"user": user_uri},
            headers={"Authorization": f"Bearer {token}"}
        )
        print(resp.json())

if __name__ == "__main__":
    asyncio.run(check_past_events())
