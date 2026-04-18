import { SalesInvoiceRow } from "@/shared/types/api";

export type CreateSalesInvoicePayload = {
  customer_id: string;
  sales_order_ref?: string;
  invoice_no: string;
  payment_method?: string;
  transfer_image_url?: string;
  items: {
    product_id: string;
    quantity: number;
    unit_price: number;
    tax_rate: number;
    design_image_url?: string;
  }[];
  discount_value: number;
  discount_type: "percentage" | "fixed";
};

export async function createSalesInvoice(payload: CreateSalesInvoicePayload) {
  const apiBaseUrl = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000/api/v1";

  const res = await fetch(`${apiBaseUrl}/sales-invoices/`, {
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
    throw new Error("Failed to create sales invoice");
  }

  return res.json() as Promise<{ success: boolean; data: SalesInvoiceRow }>;
}
