from fastapi import APIRouter

from app.modules.accounting.api.router import router as accounting_router
from app.modules.bills_of_materials.api.router import router as bills_of_materials_router
from app.modules.branches.api.router import router as branches_router
from app.modules.costing.api.router import router as costing_router
from app.modules.customers.api.router import router as customers_router
from app.modules.document_workflow.api.router import router as document_workflow_router
from app.modules.hr.api.router import router as hr_router
from app.modules.inventory.api.router import router as inventory_router
from app.modules.material_issues.api.router import router as material_issues_router
from app.modules.posting_profiles.api.router import router as posting_profiles_router
from app.modules.production_orders.api.router import router as production_orders_router
from app.modules.production_routings.api.router import router as production_routings_router
from app.modules.production_receipts.api.router import router as production_receipts_router
from app.modules.purchase_orders.api.router import router as purchase_orders_router
from app.modules.purchase_receipts.api.router import router as purchase_receipts_router
from app.modules.purchase_requests.api.router import router as purchase_requests_router
from app.modules.products.api.router import router as products_router
from app.modules.qc.api.router import router as qc_router
from app.modules.request_for_quotations.api.router import router as request_for_quotations_router
from app.modules.sales_invoices.api.router import router as sales_invoices_router
from app.modules.sales_orders.api.router import router as sales_orders_router
from app.modules.shipping.api.router import router as shipping_router
from app.modules.suppliers.api.router import router as suppliers_router
from app.modules.supplier_quotations.api.router import router as supplier_quotations_router
from app.modules.supplier_pricing.api.router import router as supplier_pricing_router
from app.modules.warehouses.api.router import router as warehouses_router

api_router = APIRouter()


@api_router.get("/health")
def healthcheck() -> dict:
    return {"success": True, "message": "healthy"}


api_router.include_router(document_workflow_router)
api_router.include_router(branches_router)
api_router.include_router(warehouses_router)
api_router.include_router(products_router)
api_router.include_router(bills_of_materials_router)
api_router.include_router(production_routings_router)
api_router.include_router(customers_router)
api_router.include_router(suppliers_router)
api_router.include_router(supplier_pricing_router)
api_router.include_router(inventory_router)
api_router.include_router(production_orders_router)
api_router.include_router(material_issues_router)
api_router.include_router(production_receipts_router)
api_router.include_router(qc_router)
api_router.include_router(costing_router)
api_router.include_router(purchase_requests_router)
api_router.include_router(request_for_quotations_router)
api_router.include_router(purchase_orders_router)
api_router.include_router(purchase_receipts_router)
api_router.include_router(sales_orders_router)
api_router.include_router(sales_invoices_router)
api_router.include_router(shipping_router)
api_router.include_router(accounting_router)
api_router.include_router(hr_router)
api_router.include_router(posting_profiles_router)
api_router.include_router(supplier_quotations_router)
