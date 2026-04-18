export async function getLogisticsSnapshot() {
  // محاكاة استدعاء API
  return {
    shippingOrders: [
      { id: "1", shipping_no: "SHP-001", customer_id: "شركة التوفيق", shipping_date: "2024-04-15", shipping_status: "SHIPPED", shipping_cost: 150 },
      { id: "2", shipping_no: "SHP-002", customer_id: "محلات الأمل", shipping_date: "2024-04-18", shipping_status: "PENDING", shipping_cost: 0 },
    ]
  };
}
