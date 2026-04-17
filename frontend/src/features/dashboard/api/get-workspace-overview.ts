import { fetchApi } from "@/shared/lib/api";
import {
  MaterialIssueRow,
  PostingProfileRow,
  ProductionOrderRow,
  ProductionReceiptRow,
  PurchaseOrderRow,
  PurchaseRequestRow,
  RfqRow,
  SupplierQuotationRow,
} from "@/shared/types/api";

export async function getWorkspaceOverview() {
  const [
    purchaseRequests,
    rfqs,
    quotations,
    purchaseOrders,
    productionOrders,
    materialIssues,
    productionReceipts,
    postingProfiles,
  ] = await Promise.all([
    fetchApi<PurchaseRequestRow[]>("/purchase-requests/", []),
    fetchApi<RfqRow[]>("/rfqs/", []),
    fetchApi<SupplierQuotationRow[]>("/supplier-quotations/", []),
    fetchApi<PurchaseOrderRow[]>("/purchase-orders/", []),
    fetchApi<ProductionOrderRow[]>("/production-orders/", []),
    fetchApi<MaterialIssueRow[]>("/material-issues/", []),
    fetchApi<ProductionReceiptRow[]>("/production-receipts/", []),
    fetchApi<PostingProfileRow[]>("/posting-profiles/", []),
  ]);

  return {
    purchaseRequests,
    rfqs,
    quotations,
    purchaseOrders,
    productionOrders,
    materialIssues,
    productionReceipts,
    postingProfiles,
  };
}
