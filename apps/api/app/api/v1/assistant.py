from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.domain.enums import LanguageCode
from app.domain.safety_rules import matches_emergency_rule
from app.intelligence.sanitizer import strip_identifying_tokens

router = APIRouter(prefix="/assistant", tags=["assistant"])


class AssistantQueryRequest(BaseModel):
    language: LanguageCode = LanguageCode.EN
    question: str = Field(min_length=1, max_length=500)


class AssistantQueryResponse(BaseModel):
    stateless: bool = True
    program_disclosure: str
    show_emergency_panel: bool
    matched_card_ids: list[str]
    answer_text: str
    human_support_option: str
    minimised_query_preview: str


@router.post(
    "/query",
    response_model=AssistantQueryResponse,
    summary="Stateless cards-first assistant gateway (no prompt or answer logging)",
)
def query_assistant(payload: AssistantQueryRequest) -> AssistantQueryResponse:
    """SRS FR-04, FR-07, FR-49..FR-52: Deterministic rules, identifier stripping, fallback."""
    emergency_triggered = matches_emergency_rule(payload.question)
    minimised = strip_identifying_tokens(payload.question)

    return AssistantQueryResponse(
        stateless=True,
        program_disclosure=(
            "Kelela's guide is a computer program, not a human counsellor or emergency service, "
            "and it can make mistakes. Do not share names or phone numbers."
        ),
        show_emergency_panel=emergency_triggered,
        matched_card_ids=[],
        answer_text=(
            "If you may be in danger right now, use Get help now above. "
            "No reviewed answer cards are indexed in this initial repository baseline yet; "
            "please browse verified services or reach human support (7711 once verified)."
        ),
        human_support_option=(
            "7711 (National GBV Hotline — confirm local hours; not an emergency dispatch service)"
        ),
        minimised_query_preview=minimised,
    )
