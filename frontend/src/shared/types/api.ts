export type ApiEnvelope<T> = {
  success: boolean;
  message: string;
  data: T;
};

export type HealthResponse = {
  success: boolean;
  message: string;
};

export type PurchaseRequestRow = {
  id: string;
  request_no: string;
  requester_id: string;
  status: string;
  items_count: number;
};

export type RfqRow = {
  id: string;
  purchase_request_id: string;
  rfq_no: string;
  status: string;
  items_count: number;
};

export type SupplierQuotationRow = {
  id: string;
  rfq_id: string;
  supplier_id: string;
  quotation_no: string;
  status: string;
  currency_code: string;
  items_count: number;
};

export type PurchaseOrderRow = {
  id: string;
  supplier_id: string;
  supplier_quotation_id?: string | null;
  order_no: string;
  status: string;
  items_count: number;
};

export type SupplierPriceRow = {
  id: string;
  supplier_id: string;
  product_id: string;
  unit_price: number;
  currency_code: string;
  minimum_order_qty: number;
  lead_time_days: number;
  is_active: boolean;
};

export type ProductionOrderRow = {
  id: string;
  order_no: string;
  product_id: string;
  warehouse_id: string;
  planned_quantity: number;
  received_quantity: number;
  status: string;
};

export type MaterialIssueRow = {
  id: string;
  production_order_id: string;
  warehouse_id: string;
  issue_no: string;
  status: string;
  items_count: number;
};

export type ProductionReceiptRow = {
  id: string;
  production_order_id: string;
  warehouse_id: string;
  receipt_no: string;
  status: string;
  items_count: number;
};

export type PurchaseReceiptRow = {
  id: string;
  purchase_order_id: string;
  warehouse_id: string;
  supplier_id: string;
  receipt_no: string;
  status: string;
  items_count: number;
};

export type SalesInvoiceRow = {
  id: string;
  customer_id: string;
  sales_order_id?: string | null;
  invoice_no: string;
  status: string;
  items_count: number;
  payment_method?: string | null;
  transfer_image_url?: string | null;
};

export type PostingProfileRow = {
  id: string;
  document_type: string;
  event_code: string;
  debit_account_id: string;
  credit_account_id: string;
  posting_key: string;
  is_active: boolean;
};

export type ComparisonRow = {
  quotation_id: string;
  supplier_id: string;
  total_amount: number;
  max_lead_time_days: number;
  price_score: number;
  lead_time_score: number;
  total_score: number;
  rank: number;
}

export type SalesOrderRow = {
  id: string;
  customer_id: string;
  order_no: string;
  status: string;
  items_count: number;
};

export type CustomerRow = {
  id: string;
  name: string;
  email?: string;
  is_active: boolean;
};

export type SupplierRow = {
  id: string;
  name: string;
  email?: string;
  is_active: boolean;
};

export type ProductRow = {
  id: string;
  name: string;
  sku: string;
  product_type: string;
  is_active: boolean;
};

export type WarehouseRow = {
  id: string;
  name: string;
  location?: string;
  is_active: boolean;
};