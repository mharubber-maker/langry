from fastapi import APIRouter, Depends, Query

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.core.database import get_db_session
from app.modules.posting_profiles.api.schemas import DocumentAccountingProfilePayload
from app.modules.posting_profiles.application.services import PostingProfileBlueprintService
from app.modules.posting_profiles.application.runtime import PostingProfileRuntimeService

router = APIRouter(prefix="/posting-profiles", tags=["posting-profiles"])


@router.get("/examples")
def get_posting_profile_examples() -> dict:
    return success_response(
        PostingProfileBlueprintService().examples(),
        "posting profile examples",
    )


@router.get("/")
def list_posting_profiles(
    _: object = Depends(require_permission("posting_profiles:read")),
    session=Depends(get_db_session),
) -> dict:
    service = PostingProfileRuntimeService(session)
    rows = [
        {
            "id": row.id,
            "document_type": row.document_type,
            "event_code": row.event_code,
            "debit_account_id": row.debit_account_id,
            "credit_account_id": row.credit_account_id,
            "cost_center_id": row.cost_center_id,
            "posting_key": row.posting_key,
            "is_active": row.is_active,
        }
        for row in service.list_active()
    ]
    return success_response(rows, "posting profiles")


@router.post("/")
def create_posting_profile(
    payload: DocumentAccountingProfilePayload,
    _: object = Depends(require_permission("posting_profiles:write")),
    session=Depends(get_db_session),
) -> dict:
    service = PostingProfileRuntimeService(session)
    row = service.create(payload.model_dump())
    session.commit()
    return success_response(
        {
            "id": row.id,
            "document_type": row.document_type,
            "event_code": row.event_code,
            "posting_key": row.posting_key,
            "is_active": row.is_active,
        },
        "posting profile created",
    )


@router.get("/resolve")
def resolve_posting_profile(
    document_type: str = Query(min_length=2, max_length=50),
    event_code: str = Query(min_length=2, max_length=50),
    _: object = Depends(require_permission("posting_profiles:read")),
    session=Depends(get_db_session),
) -> dict:
    service = PostingProfileRuntimeService(session)
    row = service.resolve(document_type=document_type, event_code=event_code)
    return success_response(
        {
            "id": row.id,
            "document_type": row.document_type,
            "event_code": row.event_code,
            "debit_account_id": row.debit_account_id,
            "credit_account_id": row.credit_account_id,
            "cost_center_id": row.cost_center_id,
            "posting_key": row.posting_key,
        },
        "posting profile resolved",
    )
