from fastapi import APIRouter

from app.core.config import get_settings

router = APIRouter(tags=["health"])


@router.get("/health", summary="Service health and prototype stage status")
def health_check() -> dict[str, object]:
    settings = get_settings()
    return {
        "status": "ok",
        "environment": settings.kelal_env,
        "synthetic_mode": settings.kelal_synthetic_mode,
        "ai_provider": settings.ai_provider,
        "layers": {
            "kelal_access_emergency_static": "IMPL",
            "kelal_connect_state_machine": "IMPL",
            "kelal_intelligence_safety_rules": "IMPL",
            "database_persistence_workflows": "FUT",
        },
    }
