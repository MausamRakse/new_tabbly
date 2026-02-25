from pydantic import BaseModel, EmailStr
from pydantic import ValidationError
from pydantic.functional_validators import model_validator
from typing import Optional
from dotenv import load_dotenv
import os


load_dotenv()


class Settings(BaseModel):
    # FastAPI / server
    app_name: str = "Mansa Tabbly Calling Agent"
    environment: str = os.getenv("ENVIRONMENT", "development")
    host: str = os.getenv("HOST", "0.0.0.0")
    port: int = int(os.getenv("PORT", "8000"))

    # Tabbly
    tabbly_org_id: int
    tabbly_api_key: str
    tabbly_agent_id: Optional[int] = None
    tabbly_base_url: str = os.getenv(
        "TABBLY_BASE_URL",
        "https://www.tabbly.io/dashboard/agents/endpoints",
    )

    # Database
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./mansa_tabby.db")

    # Calendar / booking
    calendar_provider: str = os.getenv("CALENDAR_PROVIDER", "calendly")
    calendly_api_token: Optional[str] = os.getenv("CALENDLY_API_TOKEN")
    calendly_organization: Optional[str] = os.getenv("CALENDLY_ORGANIZATION", None)
    calendly_event_type: Optional[str] = os.getenv("CALENDLY_EVENT_TYPE", None)

    # Email
    email_from_address: Optional[EmailStr] = os.getenv("EMAIL_FROM_ADDRESS") or None
    email_api_key: Optional[str] = os.getenv("EMAIL_API_KEY")
    email_api_base_url: Optional[str] = os.getenv("EMAIL_API_BASE_URL")

    # Webhooks
    webhook_secret: Optional[str] = os.getenv("WEBHOOK_SECRET")
    base_app_url: Optional[str] = os.getenv("BASE_APP_URL")

    @model_validator(mode="after")
    def _check_calendar(self) -> "Settings":
        if self.calendar_provider == "calendly":
            if not self.calendly_api_token or not self.calendly_event_type:
                # Soft warning – still allow startup, but log at runtime if used
                pass
        return self


try:
    settings = Settings(
        tabbly_org_id=int(os.getenv("TABBLY_ORG_ID", "0")),
        tabbly_api_key=os.getenv("TABBLY_API_KEY", ""),
        tabbly_agent_id=int(os.getenv("TABBLY_AGENT_ID", "0") or 0) or None,
    )
except ValidationError as e:
    # Fail fast in real deployment; during local dev this makes misconfig obvious.
    raise RuntimeError(f"Invalid configuration: {e}") from e

