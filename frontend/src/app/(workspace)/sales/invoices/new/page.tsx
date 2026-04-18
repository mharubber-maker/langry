"use client";

import { Hero } from "@/features/dashboard/components/hero";
import { createSalesInvoice } from "@/features/sales/api/create-sales-invoice";
import {
  AttachmentsAndPaymentFields,
  type PaymentMethodOption,
} from "@/shared/ui/attachments-and-payment-fields";
import Link from "next/link";
import { useState } from "react";

export default function NewSalesInvoicePage() {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [rows, setRows] = useState([1]);
  const [discountValue, setDiscountValue] = useState<number>(0);
  const [discountType, setDiscountType] = useState<"percentage" | "fixed">("percentage");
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
    const sales_order_ref = formData.get("sales_order_ref") as string;
    const invoice_no = `INV-${Math.floor(Math.random() * 10000)}`;
    
    // محاكاة رفع الصور والحصول على رابط (في بيئة حقيقية يتم رفعها لخادم تخزين أولاً)
    const transferImageName = transferInput?.files?.[0]?.name;
    const transferImageUrl = transferImageName ? `/uploads/${transferImageName}` : undefined;
    
    const items = rows.map((rowId) => {
      const designInput = form.elements.namedItem(`line_${rowId}_design`) as HTMLInputElement | null;
      const designImageName = designInput?.files?.[0]?.name;
      
      return {
        product_id: formData.get(`line_${rowId}_product`) as string,
        quantity: Number(formData.get(`line_${rowId}_qty`)),
        unit_price: Number(formData.get(`line_${rowId}_price`)),
        tax_rate: Number(formData.get(`line_${rowId}_tax`)),
        design_image_url: designImageName ? `/uploads/${designImageName}` : undefined,
      };
    });

    try {
      await createSalesInvoice({
        customer_id,
        sales_order_ref,
        invoice_no,
        payment_method: paymentMethod,
        transfer_image_url: transferImageUrl,
        items,
        discount_value: discountValue,
        discount_type: discountType,
      });
      alert("تم إصدار وحفظ الفاتورة بنجاح!");
      window.location.href = "/sales/invoices";
    } catch (error) {
      alert("حدث خطأ أثناء حفظ الفاتورة. يرجى المحاولة مرة أخرى.");
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="page-stack">
      <Hero
        eyebrow="المالية والمبيعات"
        title="إصدار فاتورة مبيعات (إدراج الدفع والمرفقات)"
        description="تسجيل فاتورة للعميل مع إمكانية إرفاق تصاميم أو مستندات، وتحديد طريقة التحصيل المطلوبة (نقدي، فودافون كاش، إنستاباي) ومرفقات التحويل إن لزم الأمر."
        badge="فاتورة مبيعات"
      />

      <form className="base-card" onSubmit={handleSubmit}>
        <div className="card-header">
          <h2 className="card-title">بيانات الفاتورة</h2>
        </div>
        <div className="card-body" style={{ display: "flex", flexDirection: "column", gap: "2rem" }}>
          
          {/* قسم بيانات العميل والتواريخ */}
          <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "1rem" }}>
            <div className="form-group">
                <label htmlFor="inv-customer">العميل</label>
                <select id="inv-customer" required className="form-control" name="customer_id">
                  <option value="">-- اختر العميل --</option>
                  <option value="1">شركة التوفيق للتجارة</option>
                  <option value="2">محلات الأمل</option>
                  <option value="3">مؤسسة النور</option>
                </select>
            </div>
            <div className="form-group">
                <label htmlFor="inv-so-ref">مرجع أمر البيع (اختياري)</label>
                <select id="inv-so-ref" className="form-control" name="sales_order_ref">
                  <option value="">-- بدون مرجع (فاتورة مباشرة) --</option>
                  <option value="SO-2604-001">SO-2604-001 - شركة التوفيق</option>
                  <option value="SO-2604-002">SO-2604-002 - محلات الأمل</option>
                </select>
            </div>
            <div className="form-group">
                <label htmlFor="inv-date">تاريخ الفاتورة</label>
                <input
                  id="inv-date"
                  name="invoice_date"
                  type="date"
                  required
                  className="form-control"
                  defaultValue={new Date().toISOString().split("T")[0]}
                />
            </div>
            <div className="form-group">
                <label htmlFor="inv-due">تاريخ الاستحقاق المتوقع</label>
                <input id="inv-due" name="due_date" type="date" required className="form-control" />
            </div>
          </div>

          {/* قسم المرفقات والدفع (مستورد كمركب UI مشترك) */}
          <AttachmentsAndPaymentFields 
            idPrefix="sales-invoice"
            paymentMethod={paymentMethod}
            onPaymentMethodChange={setPaymentMethod}
            showDesignUpload={false} // سنضع الرفع لكل صنف في الجدول
          />

          <hr style={{ border: "0", borderTop: "1px solid var(--stroke)", margin: "1rem 0" }} />

          {/* جدول الأصناف */}
          <div style={{ display: "flex", flexDirection: "column", gap: "1rem" }}>
            <h3 style={{ fontSize: "1rem", margin: 0, color: "var(--foreground)" }}>تفاصيل الأصناف المفوترة</h3>
            <div style={{ overflowX: "auto" }}>
              <table style={{ width: "100%", borderCollapse: "collapse", minWidth: "800px" }}>
                <thead>
                  <tr style={{ borderBottom: "2px solid var(--stroke)", textAlign: "right" }}>
                    <th style={{ padding: "0.75rem", color: "var(--muted)", fontWeight: 500, fontSize: "0.875rem", width: "200px" }}>الصنف / البيان</th>
                    <th style={{ padding: "0.75rem", color: "var(--muted)", fontWeight: 500, fontSize: "0.875rem" }}>صورة التصميم (اختياري)</th>
                    <th style={{ padding: "0.75rem", color: "var(--muted)", fontWeight: 500, fontSize: "0.875rem", width: "100px" }}>الكمية</th>
                    <th style={{ padding: "0.75rem", color: "var(--muted)", fontWeight: 500, fontSize: "0.875rem", width: "120px" }}>سعر الوحدة</th>
                    <th style={{ padding: "0.75rem", color: "var(--muted)", fontWeight: 500, fontSize: "0.875rem", width: "100px" }}>الضريبة (%)</th>
                    <th style={{ padding: "0.75rem", color: "var(--muted)", fontWeight: 500, fontSize: "0.875rem", width: "120px" }}>الإجمالي</th>
                  </tr>
                </thead>
                <tbody>
                  {rows.map((rowId) => (
                    <tr key={rowId} style={{ borderBottom: "1px solid var(--stroke)" }}>
                      <td style={{ padding: "0.5rem" }}>
                        <select
                          className="form-control"
                          required
                          name={`line_${rowId}_product`}
                          aria-label={`بند الفاتورة، السطر ${rowId}`}
                        >
                          <option value="">-- اختر --</option>
                          <option value="1">لانجري قطن موديل A</option>
                          <option value="2">لانجري حرير موديل B</option>
                        </select>
                      </td>
                      <td style={{ padding: "0.5rem" }}>
                        <input
                          type="file"
                          accept="image/*"
                          className="form-control"
                          name={`line_${rowId}_design`}
                          aria-label={`صورة التصميم، السطر ${rowId}`}
                          style={{ padding: "0.4rem" }}
                        />
                      </td>
                      <td style={{ padding: "0.5rem" }}>
                        <input
                          type="number"
                          className="form-control"
                          min="1"
                          defaultValue="10"
                          required
                          name={`line_${rowId}_qty`}
                          aria-label={`الكمية، السطر ${rowId}`}
                        />
                      </td>
                      <td style={{ padding: "0.5rem" }}>
                        <input
                          type="number"
                          className="form-control"
                          min="1"
                          defaultValue="150"
                          required
                          name={`line_${rowId}_price`}
                          aria-label={`سعر الوحدة، السطر ${rowId}`}
                        />
                      </td>
                      <td style={{ padding: "0.5rem" }}>
                        <input
                          type="number"
                          className="form-control"
                          min="0"
                          max="100"
                          defaultValue="14"
                          required
                          name={`line_${rowId}_tax`}
                          aria-label={`نسبة الضريبة، السطر ${rowId}`}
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
              style={{ alignSelf: "flex-start", marginBottom: "1.5rem" }}
            >
              + إضافة صنف آخر
            </button>

            {/* ملخص الفاتورة */}
            <div style={{ display: "flex", justifyContent: "flex-end", gap: "24px", flexWrap: "wrap" }}>
              <div style={{ width: "300px" }}>
                <div className="form-group">
                  <label>الخصم الإجمالي على الفاتورة</label>
                  <div style={{ display: "flex", gap: "8px" }}>
                    <input
                      type="number"
                      className="form-control"
                      min="0"
                      value={discountValue || ""}
                      onChange={(e) => setDiscountValue(Number(e.target.value))}
                      style={{ flex: 1 }}
                      placeholder="قيمة الخصم"
                    />
                    <select
                      className="form-control"
                      value={discountType}
                      onChange={(e) => setDiscountType(e.target.value as "percentage" | "fixed")}
                      style={{ width: "90px" }}
                    >
                      <option value="percentage">% نسبة</option>
                      <option value="fixed">EGP مبلغ</option>
                    </select>
                  </div>
                </div>
              </div>

              <div
                style={{
                  width: "300px",
                  background: "var(--bg-card)",
                  padding: "16px",
                  borderRadius: "12px",
                  border: "1px solid rgba(124, 142, 197, 0.1)",
                }}
              >
                <div style={{ display: "flex", justifyContent: "space-between", marginBottom: "8px" }}>
                  <span>الإجمالي الفرعي:</span>
                  <strong>1,500.00 EGP</strong>
                </div>

                {(() => {
                  const subtotal = 1500;
                  const discountAmount = discountType === "percentage" ? (subtotal * discountValue) / 100 : discountValue;
                  const afterDiscount = Math.max(0, subtotal - discountAmount);
                  const taxes = afterDiscount * 0.14;
                  const total = afterDiscount + taxes;

                  return (
                    <>
                      {discountAmount > 0 && (
                        <div
                          style={{
                            display: "flex",
                            justifyContent: "space-between",
                            marginBottom: "8px",
                            color: "var(--accent-coral)",
                          }}
                        >
                          <span>الخصم:</span>
                          <strong>- {discountAmount.toFixed(2)} EGP</strong>
                        </div>
                      )}
                      <div style={{ display: "flex", justifyContent: "space-between", marginBottom: "8px", color: "var(--muted)" }}>
                        <span>الضرائب (14%):</span>
                        <strong>{taxes.toFixed(2)} EGP</strong>
                      </div>
                      <div
                        style={{
                          display: "flex",
                          justifyContent: "space-between",
                          paddingTop: "8px",
                          borderTop: "1px solid rgba(124, 142, 197, 0.1)",
                        }}
                      >
                        <span>الإجمالي النهائي:</span>
                        <strong style={{ color: "var(--accent-blue)" }}>{total.toFixed(2)} EGP</strong>
                      </div>
                    </>
                  );
                })()}
              </div>
            </div>
          </div>
        </div>

        <div className="card-footer" style={{ justifyContent: "flex-end" }}>
          <Link href="/sales/invoices" className="ghost-btn">
            إلغاء
          </Link>
          <button type="submit" className="primary-btn" disabled={isSubmitting}>
            {isSubmitting ? "جاري الإصدار..." : "إصدار وتأكيد الفاتورة"}
          </button>
        </div>
      </form>
    </div>
  );
}
