import httpx
from typing import Optional
from .config import settings
from .tabbly_prompt import MANSA_AGENT_PROMPT


class TabblyClient:
    def __init__(self) -> None:
        self._client = httpx.AsyncClient(
            base_url=settings.tabbly_base_url,
            headers={"Content-Type": "application/json"},
            timeout=15.0,
        )

    async def create_agent(
        self,
        *,
        agent_name: str,
        agent_description: str,
        base_prompt: str,
        voice_id: Optional[int],
        language: str,
        greeting: str,
        conversation_goal: str,
    ) -> dict:
        payload = {
            "api_key": settings.tabbly_api_key,
            "agent_name": agent_name,
            "voice_id": voice_id,
            "stt_language": language,
            "custom_first_line": greeting,
            "prompt_text": base_prompt,
            # "enable_calendar_booking": "yes",  # Optional
            # "api_tools": [...]  # This needs to be populated if we want tools
        }
        resp = await self._client.post("https://www.tabbly.io/api/create-agent", json=payload)
        resp.raise_for_status()
        return resp.json()

    async def ensure_mansa_agent(self, voice_id: Optional[int], language: str) -> dict:
        return await self.create_agent(
            agent_name="Mansa IT Consultant",
            agent_description=(
                "Professional IT services consultant for Mansa Infotech "
                "handling inbound/outbound calls, lead qualification, and consultation bookings."
            ),
            base_prompt=MANSA_AGENT_PROMPT,
            voice_id=voice_id,
            language=language,
            greeting=(
                "Hello, this is the AI consultant from Mansa Infotech. "
                "How may I assist you today?"
            ),
            conversation_goal="schedule_consultation",
        )

    async def trigger_call(
        self,
        *,
        called_to: str,
        call_from: str,
        custom_first_line: str,
        custom_instruction: str,
        called_by_account: str,
        custom_identifiers: str,
    ) -> dict:
        payload = {
            "organization_id": settings.tabbly_org_id,
            "use_agent_id": settings.tabbly_agent_id,
            "called_to": called_to,
            "call_from": call_from,
            "custom_first_line": custom_first_line,
            "custom_instruction": custom_instruction,
            "called_by_account": called_by_account,
            "api_key": settings.tabbly_api_key,
            "custom_identifiers": custom_identifiers,
        }
        resp = await self._client.post(
            "https://www.tabbly.io/dashboard/agents/endpoints/trigger-call",
            json=payload,
        )
        resp.raise_for_status()
        return resp.json()


tabbly_client = TabblyClient()

