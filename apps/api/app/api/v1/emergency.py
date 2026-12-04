from fastapi import APIRouter, Response

from app.core.config import get_settings
from app.domain.emergency_data import get_active_emergency_contacts

router = APIRouter(prefix="/emergency", tags=["emergency"])


@router.get(
    "",
    summary="Read-only verified emergency options (independent of AI and database)",
)
def read_emergency_options(response: Response) -> dict[str, object]:
    """SRS FR-26..FR-31: Static verified emergency options; cacheable and DB/AI independent."""
    settings = get_settings()
    response.headers["Cache-Control"] = "public, max-age=300"
    return get_active_emergency_contacts(max_age_days=settings.emergency_number_max_age_days)
