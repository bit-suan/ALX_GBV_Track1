from datetime import UTC, date, datetime
from uuid import uuid4

from pgvector.sqlalchemy import Vector
from sqlalchemy import (
    JSON,
    Boolean,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


def _utc_now() -> datetime:
    return datetime.now(tz=UTC)


def _uuid_str() -> str:
    return str(uuid4())


class Base(DeclarativeBase):
    pass


class Organisation(Base):
    """Provider organisation (SRS Sections 6.1 & 6.4, FR-46)."""

    __tablename__ = "organisations"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    organisation_type: Mapped[str] = mapped_column(String(64), nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="pending_verification")
    verification_evidence_ref: Mapped[str | None] = mapped_column(String(255))
    verifier_name: Mapped[str | None] = mapped_column(String(120))
    verified_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    accepting_requests: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    capacity_updated_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now)


class ProviderUser(Base):
    """Authenticated provider/admin user scoped to a single organisation (Section 6.4, NFR-15)."""

    __tablename__ = "provider_users"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    organisation_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("organisations.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(48), nullable=False)
    mfa_enabled: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now)


class Service(Base):
    """Verified directory listing (FR-11, FR-20). Shelter entries never store street addresses."""

    __tablename__ = "services"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    organisation_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("organisations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    service_type: Mapped[str] = mapped_column(String(64), nullable=False)
    region: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    coverage_notes: Mapped[str] = mapped_column(Text, nullable=False)
    languages: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)
    walk_in_supported: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    cost_summary: Mapped[str] = mapped_column(String(120), nullable=False)
    hours_summary: Mapped[str | None] = mapped_column(String(160))
    accessibility_notes: Mapped[str | None] = mapped_column(Text)
    direct_contact_display: Mapped[str] = mapped_column(String(200), nullable=False)
    is_shelter: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    verification_status: Mapped[str] = mapped_column(
        String(32), nullable=False, default="unverified"
    )
    verifier_name: Mapped[str | None] = mapped_column(String(120))
    source_ref: Mapped[str | None] = mapped_column(String(255))
    last_verified_date: Mapped[date | None] = mapped_column(Date)
    expires_on: Mapped[date | None] = mapped_column(Date, index=True)
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)


class ConsentRecord(Base):
    """Immutable versioned consent evidence (FR-53 & Section 6.4)."""

    __tablename__ = "consent_records"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    consent_version: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    consent_text_version: Mapped[str] = mapped_column(String(64), nullable=False)
    purpose: Mapped[str] = mapped_column(String(120), nullable=False)
    recipient_organisation_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("organisations.id", ondelete="RESTRICT"), nullable=False
    )
    recipient_service_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("services.id", ondelete="RESTRICT"), nullable=False
    )
    allowed_fields: Mapped[list[str]] = mapped_column(JSON, nullable=False)
    consented_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    withdrawn_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class Referral(Base):
    """Survivor-approved referral request with allow-listed encrypted fields only (FR-38, FR-54)."""

    __tablename__ = "referrals"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    recipient_organisation_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("organisations.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    recipient_service_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("services.id", ondelete="RESTRICT"), nullable=False
    )
    consent_record_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("consent_records.id", ondelete="RESTRICT"), nullable=False
    )
    need_category: Mapped[str] = mapped_column(String(64), nullable=False)
    broad_region: Mapped[str] = mapped_column(String(100), nullable=False)
    safe_contact_encrypted: Mapped[str | None] = mapped_column(Text)
    safe_contact_window: Mapped[str | None] = mapped_column(String(120))
    current_state: Mapped[str] = mapped_column(String(32), nullable=False, default="Draft")
    survivor_token_hash: Mapped[str] = mapped_column(String(128), nullable=False, unique=True)
    no_response_deadline_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    no_response_flagged: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=_utc_now, onupdate=_utc_now
    )


class ReferralTransition(Base):
    """Append-only transition history (Section 6.4, FR-56)."""

    __tablename__ = "referral_transitions"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    referral_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("referrals.id", ondelete="CASCADE"), nullable=False, index=True
    )
    from_state: Mapped[str] = mapped_column(String(32), nullable=False)
    to_state: Mapped[str] = mapped_column(String(32), nullable=False)
    actor_type: Mapped[str] = mapped_column(String(32), nullable=False)
    actor_ref: Mapped[str] = mapped_column(String(64), nullable=False)
    reason_code: Mapped[str | None] = mapped_column(String(64))
    outcome: Mapped[str] = mapped_column(String(32), nullable=False, default="success")
    idempotency_key: Mapped[str | None] = mapped_column(String(128), unique=True)
    occurred_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now)


class KnowledgeSource(Base):
    """Approved-source registry entry (Section 23.2 & 23.10)."""

    __tablename__ = "knowledge_sources"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    issuing_organisation: Mapped[str] = mapped_column(String(200), nullable=False)
    title: Mapped[str] = mapped_column(String(300), nullable=False)
    source_tier: Mapped[int] = mapped_column(Integer, nullable=False)
    jurisdiction: Mapped[str] = mapped_column(String(64), nullable=False, default="ET")
    language: Mapped[str] = mapped_column(String(8), nullable=False)
    source_url: Mapped[str | None] = mapped_column(String(500))
    license_terms: Mapped[str] = mapped_column(String(200), nullable=False)
    verification_status: Mapped[str] = mapped_column(
        String(48), nullable=False, default="Pending verification"
    )
    raw_sha256: Mapped[str | None] = mapped_column(String(64))
    published_date: Mapped[date | None] = mapped_column(Date)
    accessed_date: Mapped[date | None] = mapped_column(Date)
    expires_on: Mapped[date | None] = mapped_column(Date)


class KnowledgeCard(Base):
    """Logical answer card identifier (Section 6.4 & 23.2)."""

    __tablename__ = "knowledge_cards"

    id: Mapped[str] = mapped_column(String(80), primary_key=True)
    collection: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    language: Mapped[str] = mapped_column(String(8), nullable=False, index=True)
    risk_tier: Mapped[str] = mapped_column(String(32), nullable=False, default="high")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now)


class KnowledgeCardVersion(Base):
    """Versioned, reviewed, hashed answer card with pgvector embedding (Section 9 & 23.2)."""

    __tablename__ = "knowledge_card_versions"
    __table_args__ = (UniqueConstraint("card_id", "version", name="uq_card_version"),)

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    card_id: Mapped[str] = mapped_column(
        String(80), ForeignKey("knowledge_cards.id", ondelete="CASCADE"), nullable=False, index=True
    )
    version: Mapped[int] = mapped_column(Integer, nullable=False)
    source_id: Mapped[str] = mapped_column(
        String(64), ForeignKey("knowledge_sources.id", ondelete="RESTRICT"), nullable=False
    )
    source_locator: Mapped[str] = mapped_column(String(120), nullable=False)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    body: Mapped[str] = mapped_column(Text, nullable=False)
    content_sha256: Mapped[str] = mapped_column(String(64), nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="draft")
    last_verified_date: Mapped[date | None] = mapped_column(Date)
    expires_on: Mapped[date | None] = mapped_column(Date, index=True)
    embedding: Mapped[list[float] | None] = mapped_column(Vector(1024), nullable=True)


class ReviewDecision(Base):
    """Multi-role governance sign-off (practitioner, clinician, lawyer, native speaker)."""

    __tablename__ = "review_decisions"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    card_version_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("knowledge_card_versions.id", ondelete="CASCADE"), nullable=False
    )
    reviewer_id: Mapped[str] = mapped_column(String(64), nullable=False)
    reviewer_role: Mapped[str] = mapped_column(String(48), nullable=False)
    decision: Mapped[str] = mapped_column(String(32), nullable=False)
    decided_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now)


class AuditEvent(Base):
    """Narrative-free security and workflow audit trail (FR-21, NFR-18)."""

    __tablename__ = "audit_events"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    actor_type: Mapped[str] = mapped_column(String(32), nullable=False)
    actor_ref: Mapped[str] = mapped_column(String(64), nullable=False)
    action: Mapped[str] = mapped_column(String(80), nullable=False, index=True)
    target_type: Mapped[str] = mapped_column(String(48), nullable=False)
    target_ref: Mapped[str] = mapped_column(String(64), nullable=False)
    outcome: Mapped[str] = mapped_column(String(32), nullable=False)
    occurred_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now)
