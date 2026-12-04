from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.domain.enums import ActorRole, CanonicalReferralState
from app.domain.state_machine import TransitionValidationError, validate_referral_transition

router = APIRouter(prefix="/referrals", tags=["referrals"])


class TransitionCheckRequest(BaseModel):
    current_state: CanonicalReferralState
    target_state: CanonicalReferralState
    actor_role: ActorRole
    same_organisation: bool = False
    has_valid_consent: bool = False
    reason_code: str | None = None


class TransitionCheckResponse(BaseModel):
    allowed: bool
    from_state: CanonicalReferralState
    to_state: CanonicalReferralState


@router.post(
    "/validate-transition",
    response_model=TransitionCheckResponse,
    summary="Validate a canonical 9-state referral transition (SRS FR-54..FR-56)",
)
def check_transition(payload: TransitionCheckRequest) -> TransitionCheckResponse:
    try:
        validate_referral_transition(
            current_state=payload.current_state,
            target_state=payload.target_state,
            actor_role=payload.actor_role,
            same_organisation=payload.same_organisation,
            has_valid_consent=payload.has_valid_consent,
            reason_code=payload.reason_code,
        )
    except TransitionValidationError as exc:
        raise HTTPException(
            status_code=exc.status_code,
            detail={"code": exc.code, "message": exc.message},
        ) from exc

    return TransitionCheckResponse(
        allowed=True,
        from_state=payload.current_state,
        to_state=payload.target_state,
    )
