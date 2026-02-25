
import httpx
import os
import asyncio
from dotenv import load_dotenv

load_dotenv()

async def list_event_types():
    token = os.getenv("CALENDLY_API_TOKEN")
    if not token:
        print("No CALENDLY_API_TOKEN found")
        return

    # First get user info to get the organization/user URI
    async with httpx.AsyncClient() as client:
        user_resp = await client.get(
            "https://api.calendly.com/users/me",
            headers={"Authorization": f"Bearer {token}"}
        )
        if user_resp.status_code != 200:
            print(f"Failed to get user info: {user_resp.text}")
            return
        
        user_data = user_resp.json()["resource"]
        user_uri = user_data["uri"]
        org_uri = user_data["current_organization"]
        print(f"User URI: {user_uri}")
        print(f"Org URI: {org_uri}")

        # List event types for this user
        events_resp = await client.get(
            "https://api.calendly.com/event_types",
            params={"organization": org_uri},
            headers={"Authorization": f"Bearer {token}"}
        )
        if events_resp.status_code != 200:
            print(f"Failed to get event types: {events_resp.text}")
            return
        
        events = events_resp.json()["collection"]
        print("\nAvailable Event Types (Organization):")
        for event in events:
             print(f"- {event['name']} (Active: {event['active']}): {event['uri']}")

if __name__ == "__main__":
    asyncio.run(list_event_types())
