import { fetchApi } from "@/shared/lib/api";
import { PurchaseOrderRow } from "@/shared/types/api";

export type CreatePurchaseOrderPayload = {
  supplier_id: string;
  order_no: string;
  items: {
    product_id: string;
    quantity: number;
    unit_cost: number;
  }[];
};

export async function createPurchaseOrder(payload: CreatePurchaseOrderPayload) {
  // Use fetchApi if we were doing server actions or internal fetch.
  // But this is usually called from a client component, so we use standard fetch.
  const apiBaseUrl = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000/api/v1";

  const res = await fetch(`${apiBaseUrl}/purchase-orders/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      // Include any needed headers like Authorization here.
    },
    body: JSON.stringify(payload),
  });

  if (!res.ok) {
    throw new Error("Failed to create purchase order");
  }

  return res.json() as Promise<{ success: boolean; data: PurchaseOrderRow }>;
}
