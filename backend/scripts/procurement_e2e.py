from __future__ import annotations

from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.core.database import SessionLocal
from app.modules.purchase_requests.application.runtime import PurchaseRequestRuntimeService
from app.modules.request_for_quotations.application.runtime import RequestForQuotationRuntimeService
from app.modules.supplier_quotations.application.runtime import SupplierQuotationRuntimeService
from backend_phase_one_seed import seed_database


def run_procurement_e2e() -> dict[str, str]:
    seed_database()
    session = SessionLocal()
    try:
        purchase_requests = PurchaseRequestRuntimeService(session)
        rfqs = RequestForQuotationRuntimeService(session)
        quotations = SupplierQuotationRuntimeService(session)

        pr = purchase_requests.create(
            {
                "requester_id": "buyer-demo",
                "items": [
                    {"product_id": "prod-fabric-lace", "quantity": 10},
                    {"product_id": "prod-hook-set", "quantity": 10},
                ],
            }
        )
        purchase_requests.submit(pr.id, actor_id="buyer-demo")
        purchase_requests.approve(pr.id, actor_id="proc-manager")

        rfq = rfqs.create_from_purchase_request(pr.id)
        rfqs.issue(rfq.id, actor_id="proc-manager")

        quote_alpha = quotations.create_from_rfq(
            rfq.id,
            {
                "supplier_id": "sup-alpha",
                "currency_code": "EGP",
                "use_supplier_catalog": True,
            },
        )
        quote_beta = quotations.create_from_rfq(
            rfq.id,
            {
                "supplier_id": "sup-beta",
                "currency_code": "EGP",
                "use_supplier_catalog": True,
            },
        )

        quotations.record_negotiation_round(
            quote_beta.id,
            {
                "note": "Beta improved the hook set lead time.",
                "items": [
                    {"product_id": "prod-fabric-lace", "unit_price": 117.0, "lead_time_days": 6},
                    {"product_id": "prod-hook-set", "unit_price": 36.0, "lead_time_days": 2},
                ],
            },
            actor_id="proc-buyer",
        )

        quotations.submit(quote_alpha.id, actor_id="sup-alpha-contact")
        quotations.approve(quote_alpha.id, actor_id="proc-manager")
        quotations.submit(quote_beta.id, actor_id="sup-beta-contact")
        quotations.approve(quote_beta.id, actor_id="proc-manager")

        comparison = quotations.comparison_matrix(rfq.id)
        winner = comparison[0]
        award = quotations.award(winner.quotation_id, actor_id="proc-director", reason="Best weighted commercial offer.")
        order = quotations.convert_to_purchase_order(winner.quotation_id, actor_id="proc-manager")

        session.commit()
        return {
            "purchase_request_id": pr.id,
            "rfq_id": rfq.id,
            "awarded_quotation_id": award.supplier_quotation_id,
            "purchase_order_id": order.id,
            "purchase_order_no": order.order_no,
        }
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


if __name__ == "__main__":
    result = run_procurement_e2e()
    print("Procurement E2E completed:")
    for key, value in result.items():
        print(f"- {key}: {value}")
