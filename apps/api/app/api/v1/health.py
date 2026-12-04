from fastapi import APIRouter

from app.core.config import get_settings

router = APIRouter(tags=["health"])


@router.get("/health", summary="Service health and prototype stage status")
def health_check() -> dict[str, object]:
    settings = get_settings()
    return {
        "status": "ok",
        "environment": settings.kelela_env,
        "synthetic_mode": settings.kelela_synthetic_mode,
        "ai_provider": settings.ai_provider,
        "layers": {
            "kelela_access_emergency_static": "IMPL",
            "kelela_connect_state_machine": "IMPL",
            "kelela_intelligence_safety_rules": "IMPL",
            "database_persistence_workflows": "FUT",
        },
    }
