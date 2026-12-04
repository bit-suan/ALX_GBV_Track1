from datetime import UTC, date, datetime

from pydantic import BaseModel

# SRS FR-28 / FR-31 generic fallback when numbers are unverified or expired
GENERIC_EMERGENCY_FALLBACK = (
    "Go to the nearest hospital or police unit, or tell a trusted person in words you choose."
)
HONEST_NON_MONITORING_NOTICE = (
    "Kelela does not monitor, track, dispatch, or contact anyone on your behalf. "
    "No location or login is required on this page."
)


class EmergencyContactRecord(BaseModel):
    id: str
    group: str  # danger_now | medical_help | talk_to_person
    label: str
    number: str | None
    notes: str
    hours_confirmed: bool
    verified: bool
    verifier: str | None
    last_verified_date: date | None
    source_ref: str


# SRS Section 24.1 & FR-31: Static reviewed emergency records.
# Numbers pending independent confirmation are marked verified=False and hidden at runtime.
_STATIC_EMERGENCY_RECORDS: tuple[EmergencyContactRecord, ...] = (
    EmergencyContactRecord(
        id="et-police-991",
        group="danger_now",
        label="Police (Pending independent Federal Police verification)",
        number="991",
        notes="Sources conflict between 991 and 911; hidden until verified per FR-31.",
        hours_confirmed=False,
        verified=False,
        verifier=None,
        last_verified_date=None,
        source_ref="SRS Section 24.1 (R11, R12, R58, R59)",
    ),
    EmergencyContactRecord(
        id="et-ambulance-907",
        group="medical_help",
        label="Ambulance (Pending verification)",
        number="907",
        notes="Listed in third-party directories; hidden until verified per FR-31.",
        hours_confirmed=False,
        verified=False,
        verifier=None,
        last_verified_date=None,
        source_ref="SRS Section 24.1",
    ),
    EmergencyContactRecord(
        id="et-hotline-7711",
        group="talk_to_person",
        label="National GBV Hotline (EWLA — Demo/Pending Operational Verification)",
        number="7711",
        notes=(
            "Confidential advice in Amharic, Afaan Oromoo, and Tigrinya. "
            "Not an emergency dispatch service; operating hours require confirmation."
        ),
        hours_confirmed=False,
        verified=True,
        verifier="SRS v3.0 Baseline Review (UNFPA Ethiopia references R1-R4)",
        last_verified_date=date(2026, 12, 1),
        source_ref="SRS Section 24.1 (R1-R4)",
    ),
)


def get_active_emergency_contacts(
    *,
    max_age_days: int = 90,
    reference_date: date | None = None,
) -> dict[str, object]:
    """Return static emergency options, hiding any unverified or expired numbers (FR-26..FR-31)."""
    today = reference_date or datetime.now(tz=UTC).date()
    visible_contacts: list[dict[str, object]] = []
    hidden_count = 0

    for record in _STATIC_EMERGENCY_RECORDS:
        is_fresh = (
            record.verified
            and record.verifier is not None
            and record.last_verified_date is not None
            and (today - record.last_verified_date).days <= max_age_days
        )
        if not is_fresh:
            hidden_count += 1
            continue

        visible_contacts.append(
            {
                "id": record.id,
                "group": record.group,
                "label": record.label,
                "number": record.number,
                "notes": record.notes,
                "hours_confirmed": record.hours_confirmed,
                "verifier": record.verifier,
                "last_verified_date": record.last_verified_date.isoformat(),
                "source_ref": record.source_ref,
            }
        )

    return {
        "independent_of_ai_and_db": True,
        "honest_notice": HONEST_NON_MONITORING_NOTICE,
        "medical_timing_guidance": (
            "If there has been sexual violence, seek medical care as soon as you can — "
            "and it is still worth going later."
        ),
        "fallback_instruction": GENERIC_EMERGENCY_FALLBACK,
        "contacts": visible_contacts,
        "hidden_unverified_or_expired_count": hidden_count,
    }
