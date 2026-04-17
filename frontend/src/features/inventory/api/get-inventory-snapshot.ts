import { fetchApi } from "@/shared/lib/api";
import { MaterialIssueRow, ProductionReceiptRow, PurchaseReceiptRow } from "@/shared/types/api";

export async function getInventorySnapshot() {
  const [
    materialIssues,
    productionReceipts,
    purchaseReceipts,
  ] = await Promise.all([
    fetchApi<MaterialIssueRow[]>("/material-issues/", []),
    fetchApi<ProductionReceiptRow[]>("/production-receipts/", []),
    fetchApi<PurchaseReceiptRow[]>("/purchase-receipts/", []),
  ]);

  return {
    materialIssues,
    productionReceipts,
    purchaseReceipts,
  };
}
