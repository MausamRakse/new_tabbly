import httpx
from .config import settings


async def send_confirmation_email(to: str, subject: str, body: str) -> None:
    """
    Generic email sender.
    In production, plug this into your real provider (SendGrid, SES, Mailgun, etc.).
    """
    if not settings.email_api_key or not settings.email_api_base_url or not settings.email_from_address:
        # Fallback: log-only in dev
        print("[EMAIL MOCK]", {"to": to, "subject": subject})  # noqa: T201
        return

    async with httpx.AsyncClient(timeout=10.0) as client:
        resp = await client.post(
            settings.email_api_base_url.rstrip("/") + "/send",
            json={
                "from": str(settings.email_from_address),
                "to": to,
                "subject": subject,
                "text": body,
            },
            headers={"Authorization": f"Bearer {settings.email_api_key}"},
        )
        resp.raise_for_status()

