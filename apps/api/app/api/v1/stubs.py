from fastapi import APIRouter, HTTPException, status

# SRS Section 1.4 & 8/8.1: OpenAPI contract placeholders for DB-backed workflows (FUT).
# Returning 501 ensures unimplemented endpoints never fabricate acceptance or persistence (FR-24).

auth_router = APIRouter(prefix="/auth", tags=["auth"])
organisations_router = APIRouter(prefix="/organisations", tags=["organisations"])
services_router = APIRouter(prefix="/services", tags=["services"])
consents_router = APIRouter(prefix="/consents", tags=["consents"])
cards_router = APIRouter(prefix="/cards", tags=["cards"])
knowledge_router = APIRouter(prefix="/knowledge", tags=["knowledge"])
analytics_router = APIRouter(prefix="/admin/analytics", tags=["analytics"])
audit_router = APIRouter(prefix="/audit", tags=["audit"])


def _not_implemented(feature: str) -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail={
            "status": "FUT",
            "message": (
                f"{feature} is specified in SRS v3.0 and scheduled for database integration."
            ),
        },
    )


@auth_router.get("/me", summary="Current authenticated provider/admin session [FUT]")
def auth_me() -> None:
    raise _not_implemented("Provider authentication")


@organisations_router.get("", summary="List organisations [FUT]")
def list_organisations() -> None:
    raise _not_implemented("Organisation verification and management")


@services_router.get("", summary="List verified active directory services [FUT]")
def list_services() -> None:
    raise _not_implemented("Verified directory search")


@consents_router.post("", summary="Create versioned purpose-specific consent [FUT]")
def create_consent() -> None:
    raise _not_implemented("Purpose-specific consent recording")


@cards_router.get("", summary="Read approved unexpired answer cards [FUT]")
def list_cards() -> None:
    raise _not_implemented("Reviewed answer-card store")


@knowledge_router.get("/sources", summary="List approved-source registry entries [FUT]")
def list_knowledge_sources() -> None:
    raise _not_implemented("Knowledge source governance")


@analytics_router.get("", summary="Aggregate analytics with small-cell suppression >=10 [FUT]")
def read_analytics() -> None:
    raise _not_implemented("Suppressed aggregate analytics")


@audit_router.get("", summary="Restricted narrative-free audit events [FUT]")
def read_audit_events() -> None:
    raise _not_implemented("Audit trail retrieval")
