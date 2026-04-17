import { fetchApi } from "@/shared/lib/api";
import { SalesOrderRow, SalesInvoiceRow } from "@/shared/types/api";

export async function getSalesSnapshot() {
  const [
    salesOrders,
    salesInvoices,
  ] = await Promise.all([
    fetchApi<SalesOrderRow[]>("/sales-orders/", []),
    fetchApi<SalesInvoiceRow[]>("/sales-invoices/", []),
  ]);

  return {
    salesOrders,
    salesInvoices,
  };
}
