"use client";

import { Hero } from "@/features/dashboard/components/hero";
import {
  AttachmentsAndPaymentFields,
  type PaymentMethodOption,
} from "@/shared/ui/attachments-and-payment-fields";
import { SectionCard } from "@/shared/ui/section-card";
import Link from "next/link";
import { useState } from "react";

export default function NewSalesOrderPage() {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [rows, setRows] = useState([1]);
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
      alert("تم حفظ أمر البيع بنجاح!");
      window.location.href = "/sales/orders";
    }, 1000);
  };

  return (
    <div className="page-stack">
      <Hero
        eyebrow="المبيعات"
        title="إنشاء أمر بيع جديد"
        description="في البطاقة الأولى: بيانات العميل، ثم مباشرة صور التصاميم وطريقة الدفع وصور التحويل عند الحاجة."
        badge="أمر بيع"
      />

      <form className="page-stack" onSubmit={handleSubmit}>
        <SectionCard
          kicker="الخطوة 1"
          title="بيانات الأمر، المرفقات والدفع"
          description="كل حقول الرفع وطرق الدفع (نقدي / فودافون كاش / إنستاباي) في هذه البطاقة أسفل بيانات العميل مباشرة."
        >
          <div className="standard-form">
            <p className="form-page-alert" role="note">
              <strong>تنبيه:</strong> مربع «اختر صوراً من الجهاز» أدناه هو رفع صور التصاميم. بعده تظهر أزرار طريقة الدفع؛
              عند اختيار فودافون كاش أو إنستاباي يظهر حقل إضافي لصور التحويل.
            </p>

            <div className="form-row">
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

            <h3 className="mini-title mini-title--section">صور التصاميم وطريقة الدفع</h3>
            <AttachmentsAndPaymentFields
              idPrefix="sales-so"
              paymentMethod={paymentMethod}
              onPaymentMethodChange={setPaymentMethod}
            />
          </div>
        </SectionCard>

        <SectionCard kicker="الخطوة 2" title="الأصناف المطلوبة" description="الأصناف والكميات والأسعار.">
          <div className="standard-form">
            <table className="form-table">
              <thead>
                <tr>
                  <th>الصنف</th>
                  <th>الكمية</th>
                  <th>السعر المتفق عليه</th>
                  <th>الإجمالي</th>
                </tr>
              </thead>
              <tbody>
                {rows.map((rowId) => (
                  <tr key={rowId}>
                    <td>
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
                    <td>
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
                    <td>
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
                      <span style={{ padding: "8px", display: "block", color: "var(--muted)" }}>150 EGP</span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>

            <button
              type="button"
              className="ghost-btn"
              style={{ marginTop: "12px", marginBottom: "8px" }}
              onClick={addRow}
            >
              + إضافة صنف آخر
            </button>
          </div>
        </SectionCard>

        <div className="form-actions" style={{ marginTop: 0 }}>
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
