from fastapi import APIRouter

from app.api.v1 import assistant, emergency, health, referrals, stubs

api_v1_router = APIRouter(prefix="/api/v1")

api_v1_router.include_router(health.router)
api_v1_router.include_router(emergency.router)
api_v1_router.include_router(assistant.router)
api_v1_router.include_router(referrals.router)
api_v1_router.include_router(stubs.auth_router)
api_v1_router.include_router(stubs.organisations_router)
api_v1_router.include_router(stubs.services_router)
api_v1_router.include_router(stubs.consents_router)
api_v1_router.include_router(stubs.cards_router)
api_v1_router.include_router(stubs.knowledge_router)
api_v1_router.include_router(stubs.analytics_router)
api_v1_router.include_router(stubs.audit_router)
