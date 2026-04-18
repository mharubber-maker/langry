import { fetchApi } from "@/shared/lib/api";
import { SalesOrderRow } from "@/shared/types/api";

export type CreateSalesOrderPayload = {
  customer_id: string;
  order_no: string;
  items: {
    product_id: string;
    quantity: number;
    unit_price: number;
  }[];
};

export async function createSalesOrder(payload: CreateSalesOrderPayload) {
  const apiBaseUrl = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000/api/v1";

  const res = await fetch(`${apiBaseUrl}/sales-orders/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": "Bearer langry-internal-token-xyz789",
      "x-user-id": "ui-service",
      "x-roles": "sales",
    },
    body: JSON.stringify(payload),
  });

  if (!res.ok) {
    throw new Error("Failed to create sales order");
  }

  return res.json() as Promise<{ success: boolean; data: SalesOrderRow }>;
}
