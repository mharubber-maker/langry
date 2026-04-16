from fastapi import APIRouter, Depends

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.core.database import get_db_session
from app.core.security import UserContext
from app.modules.material_issues.api.schemas import MaterialIssuePayload
from app.modules.material_issues.application.services import MaterialIssueWorkflowService
from app.modules.material_issues.application.runtime import MaterialIssueRuntimeService

router = APIRouter(prefix="/material-issues", tags=["material-issues"])


@router.get("/workflow")
def get_material_issue_workflow() -> dict:
    return success_response(
        MaterialIssueWorkflowService().checklist(),
        "material issue workflow",
    )


@router.get("/")
def list_material_issues(
    _: UserContext = Depends(require_permission("production:read")),
    session=Depends(get_db_session),
) -> dict:
    service = MaterialIssueRuntimeService(session)
    rows = [
        {
            "id": row.id,
            "production_order_id": row.production_order_id,
            "warehouse_id": row.warehouse_id,
            "issue_no": row.issue_no,
            "status": row.status,
            "items_count": len(row.items),
        }
        for row in service.list_all()
    ]
    return success_response(rows, "material issues")


@router.post("/")
def create_material_issue(
    payload: MaterialIssuePayload,
    _: UserContext = Depends(require_permission("production:write")),
    session=Depends(get_db_session),
) -> dict:
    service = MaterialIssueRuntimeService(session)
    row = service.create(payload.model_dump())
    session.commit()
    return success_response(
        {
            "id": row.id,
            "issue_no": row.issue_no,
            "status": row.status,
        },
        "material issue created",
    )


@router.post("/{issue_id}/post")
def post_material_issue(
    issue_id: str,
    user: UserContext = Depends(require_permission("production:write")),
    session=Depends(get_db_session),
) -> dict:
    service = MaterialIssueRuntimeService(session)
    row = service.post(issue_id, actor_id=user.user_id)
    session.commit()
    return success_response(
        {
            "id": row.id,
            "issue_no": row.issue_no,
            "status": row.status,
        },
        "material issue posted",
    )
