import pytest
from fastapi.testclient import TestClient

from app.domain.enums import ActorRole, CanonicalReferralState
from app.domain.state_machine import TransitionValidationError, validate_referral_transition


@pytest.mark.parametrize(
    ("current_state", "target_state", "actor_role", "same_org", "consent", "reason"),
    [
        (
            CanonicalReferralState.DRAFT,
            CanonicalReferralState.CONSENT_PENDING,
            ActorRole.SURVIVOR_SESSION,
            False,
            False,
            None,
        ),
        (
            CanonicalReferralState.CONSENT_PENDING,
            CanonicalReferralState.SUBMITTED,
            ActorRole.SYSTEM,
            False,
            True,
            None,
        ),
        (
            CanonicalReferralState.SUBMITTED,
            CanonicalReferralState.ACKNOWLEDGED,
            ActorRole.PROVIDER_STAFF,
            True,
            True,
            None,
        ),
        (
            CanonicalReferralState.ACKNOWLEDGED,
            CanonicalReferralState.ACCEPTED,
            ActorRole.PROVIDER_STAFF,
            True,
            True,
            None,
        ),
        (
            CanonicalReferralState.ACCEPTED,
            CanonicalReferralState.IN_PROGRESS,
            ActorRole.PROVIDER_STAFF,
            True,
            True,
            None,
        ),
        (
            CanonicalReferralState.IN_PROGRESS,
            CanonicalReferralState.CLOSED,
            ActorRole.PROVIDER_STAFF,
            True,
            True,
            "completed",
        ),
        (
            CanonicalReferralState.SUBMITTED,
            CanonicalReferralState.CANCELLED,
            ActorRole.SURVIVOR_SESSION,
            False,
            True,
            None,
        ),
    ],
)
def test_allowed_canonical_transitions(
    current_state: CanonicalReferralState,
    target_state: CanonicalReferralState,
    actor_role: ActorRole,
    same_org: bool,
    consent: bool,
    reason: str | None,
) -> None:
    validate_referral_transition(
        current_state=current_state,
        target_state=target_state,
        actor_role=actor_role,
        same_organisation=same_org,
        has_valid_consent=consent,
        reason_code=reason,
    )


def test_submission_blocked_without_valid_consent() -> None:
    with pytest.raises(TransitionValidationError) as exc:
        validate_referral_transition(
            current_state=CanonicalReferralState.CONSENT_PENDING,
            target_state=CanonicalReferralState.SUBMITTED,
            actor_role=ActorRole.SYSTEM,
            same_organisation=False,
            has_valid_consent=False,
        )
    assert exc.value.code == "consent_required"


def test_cross_organisation_provider_cannot_acknowledge() -> None:
    with pytest.raises(TransitionValidationError) as exc:
        validate_referral_transition(
            current_state=CanonicalReferralState.SUBMITTED,
            target_state=CanonicalReferralState.ACKNOWLEDGED,
            actor_role=ActorRole.PROVIDER_STAFF,
            same_organisation=False,
        )
    assert exc.value.code == "forbidden_tenant"


def test_programme_admin_cannot_alter_referral_status() -> None:
    with pytest.raises(TransitionValidationError) as exc:
        validate_referral_transition(
            current_state=CanonicalReferralState.SUBMITTED,
            target_state=CanonicalReferralState.ACKNOWLEDGED,
            actor_role=ActorRole.PROGRAMME_ADMIN,
            same_organisation=True,
        )
    assert exc.value.code == "forbidden_actor"


def test_decline_requires_reason_code_via_api(client: TestClient) -> None:
    response = client.post(
        "/api/v1/referrals/validate-transition",
        json={
            "current_state": "Acknowledged",
            "target_state": "Declined",
            "actor_role": "provider_staff",
            "same_organisation": True,
            "reason_code": "",
        },
    )
    assert response.status_code == 422
    assert response.json()["detail"]["code"] == "reason_code_required"
