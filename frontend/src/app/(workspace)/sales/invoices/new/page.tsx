"use client";

import { Hero } from "@/features/dashboard/components/hero";
import {
  AttachmentsAndPaymentFields,
  type PaymentMethodOption,
} from "@/shared/ui/attachments-and-payment-fields";
import { SectionCard } from "@/shared/ui/section-card";
import Link from "next/link";
import { useState } from "react";

export default function NewSalesInvoicePage() {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [rows, setRows] = useState([1]);
  const [discountValue, setDiscountValue] = useState<number>(0);
  const [discountType, setDiscountType] = useState<"percentage" | "fixed">("percentage");
  const [paymentMethod, setPaymentMethod] = useState<PaymentMethodOption>("CASH");

  const addRow = () => setRows([...rows, rows.length + 1]);

  const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const form = e.currentTarget;
    const transferInput = form.elements.namedItem("transfer_proof") as HTMLInputElement | null;
    if (paymentMethod !== "CASH" && transferInput && (!transferInput.files || transferInput.files.length === 0)) {
      alert("يرجى إرفاق صورة إيصال التحويل عند اختيار فودافون كاش أو إنستاباي.");
      return;
    }

    setIsSubmitting(true);
    setTimeout(() => {
      setIsSubmitting(false);
      alert("تم إصدار وحفظ الفاتورة بنجاح!");
      window.location.href = "/sales";
    }, 1000);
  };

  return (
    <div className="page-stack">
      <Hero
        eyebrow="المالية والمبيعات"
        title="إصدار فاتورة مبيعات"
        description="تسجيل فاتورة للعميل مع إمكانية إرفاق تصاميم أو مستندات، وتحديد طريقة التحصيل ومرفقات التحويل."
        badge="فاتورة مبيعات"
      />

      <form className="page-stack" onSubmit={handleSubmit}>
        <SectionCard
          kicker="الخطوة 1"
          title="بيانات الفاتورة، المرفقات والدفع"
          description="بعد بيانات العميل والتواريخ مباشرة: رفع صور التصاميم واختيار طريقة الدفع (نقدي / فودافون كاش / إنستاباي) وصور التحويل عند الحاجة."
        >
          <div className="standard-form">
            <p className="form-page-alert" role="note">
              <strong>تنبيه:</strong> حقول الرفع وطرق الدفع في هذه البطاقة أسفل التواريخ — ليس في بطاقة منفصلة.
            </p>

            <div className="form-row">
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
            </div>

            <div className="form-row">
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

            <h3 className="mini-title mini-title--section">صور التصاميم وطريقة الدفع</h3>
            <AttachmentsAndPaymentFields
              idPrefix="inv-new"
              paymentMethod={paymentMethod}
              onPaymentMethodChange={setPaymentMethod}
            />
          </div>
        </SectionCard>

        <SectionCard kicker="الخطوة 2" title="تفاصيل الأصناف المفوترة">
          <div className="standard-form">
            <table className="form-table">
              <thead>
                <tr>
                  <th>الصنف / البيان</th>
                  <th>الكمية</th>
                  <th>سعر الوحدة</th>
                  <th>الضريبة (%)</th>
                  <th>الإجمالي</th>
                </tr>
              </thead>
              <tbody>
                {rows.map((rowId) => (
                  <tr key={rowId}>
                    <td>
                      <select className="form-control" required aria-label={`بند الفاتورة، السطر ${rowId}`}>
                        <option value="">-- اختر --</option>
                        <option value="1">لانجري قطن موديل A</option>
                        <option value="2">لانجري حرير موديل B</option>
                      </select>
                    </td>
                    <td>
                      <input
                        type="number"
                        className="form-control"
                        min="1"
                        defaultValue="10"
                        required
                        aria-label={`الكمية، السطر ${rowId}`}
                      />
                    </td>
                    <td>
                      <input
                        type="number"
                        className="form-control"
                        min="1"
                        defaultValue="150"
                        required
                        aria-label={`سعر الوحدة، السطر ${rowId}`}
                      />
                    </td>
                    <td>
                      <input
                        type="number"
                        className="form-control"
                        min="0"
                        max="100"
                        defaultValue="14"
                        required
                        aria-label={`نسبة الضريبة، السطر ${rowId}`}
                      />
                    </td>
                    <td>
                      <span style={{ padding: "8px", display: "block", color: "var(--muted)" }}>1,710 EGP</span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>

            <button type="button" className="ghost-btn" style={{ marginTop: "12px", marginBottom: "24px" }} onClick={addRow}>
              + إضافة بند للفاتورة
            </button>

            <div style={{ display: "flex", justifyContent: "flex-end", gap: "24px", marginBottom: "20px", flexWrap: "wrap" }}>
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
        </SectionCard>

        <div className="form-actions" style={{ marginTop: 0 }}>
          <Link href="/sales" className="ghost-btn">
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
