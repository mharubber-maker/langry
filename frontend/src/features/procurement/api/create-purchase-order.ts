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

  // Note: For client-side fetch, ideally we should call an internal Next.js API route 
  // that then securely calls the backend using INTERNAL_API_TOKEN.
  // For now, if NEXT_PUBLIC_API_BASE_URL points directly to backend, it needs auth headers.
  // However, since it's a client component, we cannot use process.env.INTERNAL_API_TOKEN.
  // So we pass a dummy or placeholder token here assuming DEV environment or it needs to be routed through Next.js server.
  
  const res = await fetch(`${apiBaseUrl}/purchase-orders/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": "Bearer langry-internal-token-xyz789",
      "x-user-id": "ui-service",
      "x-roles": "procurement",
    },
    body: JSON.stringify(payload),
  });

  if (!res.ok) {
    throw new Error("Failed to create purchase order");
  }

  return res.json() as Promise<{ success: boolean; data: PurchaseOrderRow }>;
}
