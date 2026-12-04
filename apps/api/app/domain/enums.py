from enum import StrEnum


class ImplementationStatus(StrEnum):
    """SRS Section 1.4 implementation status labels."""

    IMPL = "IMPL"
    SIM = "SIM"
    FUT = "FUT"
    PARTNER = "PARTNER"


class LanguageCode(StrEnum):
    """SRS FR-01 supported languages."""

    EN = "en"
    AM = "am"
    OM = "om"
    TI = "ti"


class TranslationReviewStatus(StrEnum):
    """SRS FR-01 language review status."""

    REVIEWED = "reviewed"
    DRAFT = "draft translation"


class CanonicalReferralState(StrEnum):
    """SRS FR-54 & Section 21.2 canonical backend referral states."""

    DRAFT = "Draft"
    CONSENT_PENDING = "Consent Pending"
    SUBMITTED = "Submitted"
    ACKNOWLEDGED = "Acknowledged"
    ACCEPTED = "Accepted"
    DECLINED = "Declined"
    IN_PROGRESS = "In Progress"
    CLOSED = "Closed"
    CANCELLED = "Cancelled"


class ActorRole(StrEnum):
    """Actors interacting with the referral state machine (FR-55)."""

    SURVIVOR_SESSION = "survivor_session"
    SYSTEM = "system"
    PROVIDER_STAFF = "provider_staff"
    ORG_ADMIN = "org_admin"
    PROGRAMME_ADMIN = "programme_admin"
    KNOWLEDGE_REVIEWER = "knowledge_reviewer"


class GbvimsCategoryGroup(StrEnum):
    """SRS FR-05 eight plain-language groups (aggregate mapping only)."""

    PHYSICAL_HARM = "physical_harm"
    SEXUAL_VIOLENCE = "sexual_violence"
    PARTNER_FAMILY_CONTROL = "partner_family_control"
    ECONOMIC_CONTROL = "economic_control"
    MARRIAGE_OR_CUTTING = "marriage_or_cutting"
    ONLINE_ABUSE = "online_abuse"
    EXPLOITATION_TRAFFICKING = "exploitation_trafficking"
    UNSURE = "unsure"
