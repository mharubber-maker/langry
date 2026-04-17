import { fetchApi } from "@/shared/lib/api";
import {
  ComparisonRow,
  PurchaseOrderRow,
  PurchaseRequestRow,
  RfqRow,
  SupplierPriceRow,
  SupplierQuotationRow,
} from "@/shared/types/api";

export async function getProcurementSnapshot() {
  const [
    purchaseRequests,
    rfqs,
    quotations,
    purchaseOrders,
    supplierPrices,
  ] = await Promise.all([
    fetchApi<PurchaseRequestRow[]>("/purchase-requests/", []),
    fetchApi<RfqRow[]>("/rfqs/", []),
    fetchApi<SupplierQuotationRow[]>("/supplier-quotations/", []),
    fetchApi<PurchaseOrderRow[]>("/purchase-orders/", []),
    fetchApi<SupplierPriceRow[]>("/supplier-prices/", []),
  ]);

  const comparison =
    rfqs.length > 0
      ? await fetchApi<ComparisonRow[]>(
          `/rfqs/${rfqs[0].id}/comparison`,
          [],
        )
      : [];

  return {
    purchaseRequests,
    rfqs,
    quotations,
    purchaseOrders,
    supplierPrices,
    comparison,
  };
}
