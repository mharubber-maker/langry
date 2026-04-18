"use client";

import { Hero } from "@/features/dashboard/components/hero";
import { createSalesOrder } from "@/features/sales/api/create-sales-order";
import {
  AttachmentsAndPaymentFields,
  type PaymentMethodOption,
} from "@/shared/ui/attachments-and-payment-fields";
import Link from "next/link";
import { useState } from "react";

export default function NewSalesOrderPage() {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [rows, setRows] = useState([1]);
  const [paymentMethod, setPaymentMethod] = useState<PaymentMethodOption>("CASH");

  const addRow = () => setRows([...rows, rows.length + 1]);

  const handleSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const form = e.currentTarget;
    const transferInput = form.elements.namedItem("transfer_proof") as HTMLInputElement | null;
    
    if ((paymentMethod === "VODAFONE_CASH" || paymentMethod === "INSTAPAY") && (!transferInput || !transferInput.files?.length)) {
      alert("برجاء إرفاق صورة التحويل.");
      return;
    }

    setIsSubmitting(true);
    
    // Build payload
    const formData = new FormData(form);
    const customer_id = formData.get("customer_id") as string;
    const order_no = `SO-${Math.floor(Math.random() * 10000)}`;
    const items = rows.map((rowId) => ({
      product_id: formData.get(`line_${rowId}_product`) as string,
      quantity: Number(formData.get(`line_${rowId}_qty`)),
      unit_price: Number(formData.get(`line_${rowId}_price`)),
    }));

    try {
      await createSalesOrder({
        customer_id,
        order_no,
        items,
      });
      alert("تم حفظ أمر البيع بنجاح!");
      window.location.href = "/sales/orders";
    } catch (error) {
      alert("حدث خطأ أثناء حفظ أمر البيع. يرجى المحاولة مرة أخرى.");
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="page-stack">
      <Hero
        eyebrow="المبيعات"
        title="إنشاء أمر بيع جديد (إدراج الدفع والمرفقات)"
        description="هذه الشاشة تمثل مسودة لأمر بيع، مع إضافة متطلبات المصنع لرفع صور التصاميم واختيار طريقة الدفع المطلوبة (نقدي، فودافون كاش، إنستاباي) ورفع إثبات التحويل إن لزم الأمر."
      />

      <form className="base-card" onSubmit={handleSubmit}>
        <div className="card-header">
          <h2 className="card-title">بيانات الأمر</h2>
        </div>
        <div className="card-body" style={{ display: "flex", flexDirection: "column", gap: "2rem" }}>
          
          {/* قسم بيانات العميل والتواريخ */}
          <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "1rem" }}>
            <div className="form-group">
                <label htmlFor="sales-customer">العميل</label>
                <select id="sales-customer" name="customer_id" required className="form-control">
                  <option value="">-- اختر العميل --</option>
                  <option value="1">شركة التوفيق للتجارة</option>
                  <option value="2">محلات الأمل</option>
                  <option value="3">مؤسسة النور</option>
                </select>
            </div>
            <div className="form-group">
                <label htmlFor="sales-order-date">تاريخ الأمر</label>
                <input
                  id="sales-order-date"
                  name="order_date"
                  type="date"
                  required
                  className="form-control"
                  defaultValue={new Date().toISOString().split("T")[0]}
                />
            </div>
          </div>

          {/* قسم المرفقات والدفع (مستورد كمركب UI مشترك) */}
          <AttachmentsAndPaymentFields 
            idPrefix="sales-order"
            paymentMethod={paymentMethod}
            onPaymentMethodChange={setPaymentMethod}
            showDesignUpload={false}
          />

          <hr style={{ border: "0", borderTop: "1px solid var(--border)", margin: "1rem 0" }} />

          {/* جدول الأصناف */}
          <div style={{ display: "flex", flexDirection: "column", gap: "1rem" }}>
            <h3 style={{ fontSize: "1rem", margin: 0, color: "var(--foreground)" }}>الأصناف المطلوبة</h3>
            <div style={{ overflowX: "auto" }}>
              <table style={{ width: "100%", borderCollapse: "collapse", minWidth: "600px" }}>
                <thead>
                  <tr style={{ borderBottom: "2px solid var(--border)", textAlign: "right" }}>
                    <th style={{ padding: "0.75rem", color: "var(--muted)", fontWeight: 500, fontSize: "0.875rem" }}>الصنف</th>
                    <th style={{ padding: "0.75rem", color: "var(--muted)", fontWeight: 500, fontSize: "0.875rem", width: "120px" }}>الكمية</th>
                    <th style={{ padding: "0.75rem", color: "var(--muted)", fontWeight: 500, fontSize: "0.875rem", width: "150px" }}>السعر المتفق عليه</th>
                    <th style={{ padding: "0.75rem", color: "var(--muted)", fontWeight: 500, fontSize: "0.875rem", width: "150px" }}>الإجمالي</th>
                  </tr>
                </thead>
                <tbody>
                  {rows.map((rowId) => (
                    <tr key={rowId} style={{ borderBottom: "1px solid var(--border-light)" }}>
                      <td style={{ padding: "0.5rem" }}>
                        <select
                          className="form-control"
                          name={`line_${rowId}_product`}
                          required
                          aria-label={`الصنف، السطر ${rowId}`}
                        >
                          <option value="">-- اختر --</option>
                          <option value="1">لانجري قطن موديل A</option>
                          <option value="2">لانجري حرير موديل B</option>
                        </select>
                      </td>
                      <td style={{ padding: "0.5rem" }}>
                        <input
                          type="number"
                          className="form-control"
                          name={`line_${rowId}_qty`}
                          min="1"
                          defaultValue="1"
                          required
                          aria-label={`الكمية، السطر ${rowId}`}
                        />
                      </td>
                      <td style={{ padding: "0.5rem" }}>
                        <input
                          type="number"
                          className="form-control"
                          name={`line_${rowId}_price`}
                          min="1"
                          defaultValue="150"
                          required
                          aria-label={`السعر، السطر ${rowId}`}
                        />
                      </td>
                      <td>
                        <span style={{ padding: "8px", display: "block", color: "var(--muted)" }}>-</span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <button
              type="button"
              className="ghost-btn"
              onClick={addRow}
              style={{ alignSelf: "flex-start" }}
            >
              + إضافة صنف آخر
            </button>
          </div>
        </div>

        <div className="card-footer" style={{ justifyContent: "flex-end" }}>
          <Link href="/sales" className="ghost-btn">
            إلغاء
          </Link>
          <button type="submit" className="primary-btn" disabled={isSubmitting}>
            {isSubmitting ? "جاري الحفظ..." : "حفظ وتأكيد الأمر"}
          </button>
        </div>
      </form>
    </div>
  );
}