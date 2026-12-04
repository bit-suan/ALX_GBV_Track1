from dataclasses import dataclass

from app.domain.enums import ActorRole, CanonicalReferralState


class TransitionValidationError(Exception):
    """Non-sensitive error raised for invalid, stale, or unauthorised transitions (FR-56)."""

    def __init__(self, code: str, message: str, status_code: int = 409) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.status_code = status_code


@dataclass(frozen=True)
class TransitionRule:
    allowed_actors: frozenset[ActorRole]
    requires_reason_code: bool = False
    requires_valid_consent: bool = False


# SRS Section 21.2 Canonical Backend Referral State Machine
ALLOWED_TRANSITIONS: dict[tuple[CanonicalReferralState, CanonicalReferralState], TransitionRule] = {
    (CanonicalReferralState.DRAFT, CanonicalReferralState.CONSENT_PENDING): TransitionRule(
        allowed_actors=frozenset({ActorRole.SURVIVOR_SESSION}),
    ),
    (CanonicalReferralState.DRAFT, CanonicalReferralState.CANCELLED): TransitionRule(
        allowed_actors=frozenset({ActorRole.SURVIVOR_SESSION}),
    ),
    (CanonicalReferralState.CONSENT_PENDING, CanonicalReferralState.SUBMITTED): TransitionRule(
        allowed_actors=frozenset({ActorRole.SYSTEM}),
        requires_valid_consent=True,
    ),
    (CanonicalReferralState.CONSENT_PENDING, CanonicalReferralState.CANCELLED): TransitionRule(
        allowed_actors=frozenset({ActorRole.SURVIVOR_SESSION}),
    ),
    (CanonicalReferralState.SUBMITTED, CanonicalReferralState.ACKNOWLEDGED): TransitionRule(
        allowed_actors=frozenset({ActorRole.PROVIDER_STAFF}),
    ),
    (CanonicalReferralState.SUBMITTED, CanonicalReferralState.DECLINED): TransitionRule(
        allowed_actors=frozenset({ActorRole.PROVIDER_STAFF}),
        requires_reason_code=True,
    ),
    (CanonicalReferralState.SUBMITTED, CanonicalReferralState.CANCELLED): TransitionRule(
        allowed_actors=frozenset({ActorRole.SURVIVOR_SESSION}),
    ),
    (CanonicalReferralState.ACKNOWLEDGED, CanonicalReferralState.ACCEPTED): TransitionRule(
        allowed_actors=frozenset({ActorRole.PROVIDER_STAFF}),
    ),
    (CanonicalReferralState.ACKNOWLEDGED, CanonicalReferralState.DECLINED): TransitionRule(
        allowed_actors=frozenset({ActorRole.PROVIDER_STAFF}),
        requires_reason_code=True,
    ),
    (CanonicalReferralState.ACKNOWLEDGED, CanonicalReferralState.CANCELLED): TransitionRule(
        allowed_actors=frozenset({ActorRole.SURVIVOR_SESSION}),
    ),
    (CanonicalReferralState.ACCEPTED, CanonicalReferralState.IN_PROGRESS): TransitionRule(
        allowed_actors=frozenset({ActorRole.PROVIDER_STAFF}),
    ),
    (CanonicalReferralState.ACCEPTED, CanonicalReferralState.CANCELLED): TransitionRule(
        allowed_actors=frozenset({ActorRole.SURVIVOR_SESSION}),
    ),
    (CanonicalReferralState.IN_PROGRESS, CanonicalReferralState.CLOSED): TransitionRule(
        allowed_actors=frozenset({ActorRole.PROVIDER_STAFF}),
        requires_reason_code=True,
    ),
    (CanonicalReferralState.IN_PROGRESS, CanonicalReferralState.CANCELLED): TransitionRule(
        allowed_actors=frozenset({ActorRole.SURVIVOR_SESSION}),
    ),
}


def validate_referral_transition(
    *,
    current_state: CanonicalReferralState,
    target_state: CanonicalReferralState,
    actor_role: ActorRole,
    same_organisation: bool,
    has_valid_consent: bool = False,
    reason_code: str | None = None,
) -> None:
    """Validate a canonical referral transition and raise a non-sensitive error on failure."""
    rule = ALLOWED_TRANSITIONS.get((current_state, target_state))
    if rule is None:
        raise TransitionValidationError(
            code="invalid_transition",
            message="The requested referral status transition is not permitted.",
            status_code=409,
        )

    if actor_role not in rule.allowed_actors:
        raise TransitionValidationError(
            code="forbidden_actor",
            message="Actor is not authorised to perform this action.",
            status_code=403,
        )

    if actor_role == ActorRole.PROVIDER_STAFF and not same_organisation:
        raise TransitionValidationError(
            code="forbidden_tenant",
            message="Actor is not authorised to access this referral.",
            status_code=403,
        )

    if rule.requires_valid_consent and not has_valid_consent:
        raise TransitionValidationError(
            code="consent_required",
            message="Valid purpose-specific consent is required before submission.",
            status_code=422,
        )

    if rule.requires_reason_code and not (reason_code and reason_code.strip()):
        raise TransitionValidationError(
            code="reason_code_required",
            message="A non-sensitive reason code is required for this transition.",
            status_code=422,
        )
