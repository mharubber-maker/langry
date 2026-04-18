"use client";

import { Hero } from "@/features/dashboard/components/hero";
import { createPurchaseOrder } from "@/features/procurement/api/create-purchase-order";
import {
  AttachmentsAndPaymentFields,
  type PaymentMethodOption,
} from "@/shared/ui/attachments-and-payment-fields";
import { useState } from "react";

export default function NewPurchaseOrderPage() {
  const [rows, setRows] = useState<number[]>([1]);
  const [isSubmitting, setIsSubmitting] = useState(false);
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
    const supplier_id = formData.get("supplier_id") as string;
    const order_no = `PO-${Math.floor(Math.random() * 10000)}`;
    const items = rows.map((rowId) => ({
      product_id: formData.get(`line_${rowId}_product`) as string,
      quantity: Number(formData.get(`line_${rowId}_qty`)),
      unit_cost: Number(formData.get(`line_${rowId}_cost`)),
    }));

    try {
      await createPurchaseOrder({
        supplier_id,
        order_no,
        items,
      });
      alert("تم حفظ أمر الشراء بنجاح!");
      window.location.href = "/procurement/orders";
    } catch (error) {
      alert("حدث خطأ أثناء حفظ أمر الشراء. يرجى المحاولة مرة أخرى.");
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="page-stack">
      <Hero
        eyebrow="أمر شراء جديد"
        title="تأكيد الشراء (إدراج الدفع والمرفقات)"
        description="هذه الشاشة تمثل مسودة لأمر شراء، مع إضافة متطلبات المصنع لرفع صور التصاميم واختيار طريقة الدفع المطلوبة (نقدي، فودافون كاش، إنستاباي) ورفع إثبات التحويل إن لزم الأمر."
      />

      <form className="base-card" onSubmit={handleSubmit}>
        <div className="card-header">
          <h2 className="card-title">بيانات الأمر</h2>
        </div>
        <div className="card-body" style={{ display: "flex", flexDirection: "column", gap: "2rem" }}>
          
          {/* قسم الموردين */}
          <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "1rem" }}>
            <div className="form-group">
                <label htmlFor="po-supplier">المورد</label>
                <select id="po-supplier" name="supplier_id" required className="form-control">
                  <option value="">-- اختر المورد --</option>
                  {/* These should ideally be fetched from the backend */}
                  <option value="1">مصنع الخيوط الذهبية</option>
                  <option value="2">شركة الأقمشة الحديثة</option>
                  <option value="3">مورد الإكسسوارات الفنية</option>
                </select>
            </div>
            <div className="form-group">
                <label htmlFor="po-date">تاريخ الإصدار المتوقع</label>
                <input
                  type="date"
                  id="po-date"
                  className="form-control"
                  defaultValue={new Date().toISOString().split("T")[0]}
                />
            </div>
          </div>

          {/* قسم المرفقات والدفع (مستورد كمركب UI مشترك) */}
          <AttachmentsAndPaymentFields 
            idPrefix="procurement-order"
            paymentMethod={paymentMethod}
            onPaymentMethodChange={setPaymentMethod}
            showDesignUpload={false}
          />

          <hr style={{ border: "0", borderTop: "1px solid var(--border)", margin: "1rem 0" }} />

          {/* جدول الأصناف */}
          <div style={{ display: "flex", flexDirection: "column", gap: "1rem" }}>
            <h3 style={{ fontSize: "1rem", margin: 0, color: "var(--foreground)" }}>أصناف أمر الشراء</h3>
            <div style={{ overflowX: "auto" }}>
              <table style={{ width: "100%", borderCollapse: "collapse", minWidth: "600px" }}>
                <thead>
                  <tr style={{ borderBottom: "2px solid var(--border)", textAlign: "right" }}>
                    <th style={{ padding: "0.75rem", color: "var(--muted)", fontWeight: 500, fontSize: "0.875rem" }}>الصنف</th>
                    <th style={{ padding: "0.75rem", color: "var(--muted)", fontWeight: 500, fontSize: "0.875rem", width: "120px" }}>الكمية</th>
                    <th style={{ padding: "0.75rem", color: "var(--muted)", fontWeight: 500, fontSize: "0.875rem", width: "150px" }}>سعر الوحدة</th>
                    <th style={{ padding: "0.75rem", color: "var(--muted)", fontWeight: 500, fontSize: "0.875rem", width: "150px" }}>الإجمالي</th>
                  </tr>
                </thead>
                <tbody>
                  {rows.map((rowId) => (
                    <tr key={rowId} style={{ borderBottom: "1px solid var(--border-light)" }}>
                      <td style={{ padding: "0.5rem" }}>
                        <select
                          required
                          name={`line_${rowId}_product`}
                          className="form-control"
                          aria-label={`الصنف، السطر ${rowId}`}
                        >
                          <option value="">-- اختر --</option>
                          {/* These should ideally be fetched from the backend */}
                          <option value="1">قماش قطن عرض 150</option>
                          <option value="2">شريط مطاطي عرض 2 سم</option>
                        </select>
                      </td>
                      <td style={{ padding: "0.5rem" }}>
                        <input
                          required
                          type="number"
                          name={`line_${rowId}_qty`}
                          min="1"
                          className="form-control"
                          aria-label={`الكمية، السطر ${rowId}`}
                        />
                      </td>
                      <td style={{ padding: "0.5rem" }}>
                        <input
                          required
                          type="number"
                          step="0.01"
                          name={`line_${rowId}_cost`}
                          className="form-control"
                          aria-label={`التكلفة، السطر ${rowId}`}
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
              + إضافة صنف
            </button>
          </div>

        </div>
        <div className="card-footer" style={{ justifyContent: "flex-end" }}>
          <button type="submit" className="primary-btn" disabled={isSubmitting}>
            {isSubmitting ? "جاري الحفظ..." : "حفظ الأمر"}
          </button>
        </div>
      </form>
    </div>
  );
}