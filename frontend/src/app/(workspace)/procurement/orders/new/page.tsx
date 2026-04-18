"use client";

import { Hero } from "@/features/dashboard/components/hero";
import {
  AttachmentsAndPaymentFields,
  type PaymentMethodOption,
} from "@/shared/ui/attachments-and-payment-fields";
import { SectionCard } from "@/shared/ui/section-card";
import Link from "next/link";
import { useState } from "react";

export default function NewPurchaseOrderPage() {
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
      alert("تم حفظ أمر الشراء بنجاح!");
      window.location.href = "/procurement/orders";
    }, 1000);
  };

  return (
    <div className="page-stack">
      <Hero
        eyebrow="المشتريات"
        title="إنشاء أمر شراء جديد"
        description="في البطاقة الأولى: المورد والتواريخ، ثم مباشرة صور التصاميم وطريقة الدفع وصور التحويل عند الحاجة."
        badge="أمر شراء"
      />

      <form className="page-stack" onSubmit={handleSubmit}>
        <SectionCard
          kicker="الخطوة 1"
          title="بيانات أمر الشراء، المرفقات والدفع"
          description="حقول رفع الصور وطرق الدفع (نقدي / فودافون كاش / إنستاباي) في هذه البطاقة أسفل المورد مباشرة."
        >
          <div className="standard-form">
            <p className="form-page-alert" role="note">
              <strong>تنبيه:</strong> «اختر صوراً من الجهاز» لصور التصاميم المعتمدة؛ ثم اختر طريقة الدفع؛ عند فودافون كاش أو
              إنستاباي يظهر رفع صور التحويل.
            </p>

            <div className="form-row">
              <div className="form-group">
                <label htmlFor="po-supplier">المورد</label>
                <select id="po-supplier" name="supplier_id" required className="form-control">
                  <option value="">-- اختر المورد --</option>
                  <option value="1">مصنع الخيوط الذهبية</option>
                  <option value="2">شركة الأقمشة الحديثة</option>
                  <option value="3">مورد الإكسسوارات الفنية</option>
                </select>
              </div>
              <div className="form-group">
                <label htmlFor="po-order-date">تاريخ الأمر</label>
                <input
                  id="po-order-date"
                  name="order_date"
                  type="date"
                  required
                  className="form-control"
                  defaultValue={new Date().toISOString().split("T")[0]}
                />
              </div>
              <div className="form-group">
                <label htmlFor="po-expected">تاريخ التوريد المتوقع</label>
                <input id="po-expected" name="expected_date" type="date" className="form-control" />
              </div>
            </div>

            <h3 className="mini-title mini-title--section">صور التصاميم وطريقة الدفع</h3>
            <AttachmentsAndPaymentFields
              idPrefix="po-new"
              paymentMethod={paymentMethod}
              onPaymentMethodChange={setPaymentMethod}
            />
          </div>
        </SectionCard>

        <SectionCard kicker="الخطوة 2" title="الأصناف المطلوب توريدها" description="الأصناف والكميات وتكلفة الوحدة.">
          <div className="standard-form">
            <table className="form-table">
              <thead>
                <tr>
                  <th>الصنف</th>
                  <th>الكمية</th>
                  <th>تكلفة الوحدة</th>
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
                        <option value="1">قماش قطن عرض 150</option>
                        <option value="2">شريط مطاطي عرض 2 سم</option>
                      </select>
                    </td>
                    <td>
                      <input
                        type="number"
                        className="form-control"
                        name={`line_${rowId}_qty`}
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
                        name={`line_${rowId}_cost`}
                        min="1"
                        defaultValue="45"
                        required
                        aria-label={`تكلفة الوحدة، السطر ${rowId}`}
                      />
                    </td>
                    <td>
                      <span style={{ padding: "8px", display: "block", color: "var(--muted)" }}>450 EGP</span>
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
          <Link href="/procurement" className="ghost-btn">
            إلغاء
          </Link>
          <button type="submit" className="primary-btn" disabled={isSubmitting}>
            {isSubmitting ? "جاري الحفظ..." : "حفظ أمر الشراء"}
          </button>
        </div>
      </form>
    </div>
  );
}
