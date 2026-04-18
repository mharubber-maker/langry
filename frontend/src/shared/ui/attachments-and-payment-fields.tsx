"use client";

import { ImageFileField } from "@/shared/ui/image-file-field";

export type PaymentMethodOption = "CASH" | "VODAFONE_CASH" | "INSTAPAY";

type AttachmentsAndPaymentFieldsProps = {
  paymentMethod: PaymentMethodOption;
  onPaymentMethodChange: (value: PaymentMethodOption) => void;
  /** بادئة فريدة لـ id التسميات (عند وجود أكثر من نموذج في الصفحة) */
  idPrefix: string;
  showDesignUpload?: boolean;
};

export function AttachmentsAndPaymentFields({
  paymentMethod,
  onPaymentMethodChange,
  idPrefix,
  showDesignUpload = true,
}: AttachmentsAndPaymentFieldsProps) {
  const payLabelId = `${idPrefix}-pay-label`;
  const needsTransferProof = paymentMethod !== "CASH";

  return (
    <>
      {showDesignUpload ? (
        <ImageFileField
          label="صور التصاميم"
          hint="ارفع صور الموديلات أو التصاميم المرجعية (JPG أو PNG) — يمكن اختيار أكثر من ملف."
          multiple
          name="design_images"
        />
      ) : null}

      <div className="form-group payment-block-highlight">
        <span className="payment-block-title" id={payLabelId}>
          اختر طريقة التحصيل المفضلة:
        </span>
        <div className="payment-method-options" role="radiogroup" aria-labelledby={payLabelId}>
          <label className={paymentMethod === "CASH" ? "is-selected" : ""}>
            <input
              type="radio"
              name="payment_method"
              value="CASH"
              checked={paymentMethod === "CASH"}
              onChange={() => onPaymentMethodChange("CASH")}
            />
            <span>نقدي</span>
          </label>
          <label className={paymentMethod === "VODAFONE_CASH" ? "is-selected" : ""}>
            <input
              type="radio"
              name="payment_method"
              value="VODAFONE_CASH"
              checked={paymentMethod === "VODAFONE_CASH"}
              onChange={() => onPaymentMethodChange("VODAFONE_CASH")}
            />
            <span>فودافون كاش</span>
          </label>
          <label className={paymentMethod === "INSTAPAY" ? "is-selected" : ""}>
            <input
              type="radio"
              name="payment_method"
              value="INSTAPAY"
              checked={paymentMethod === "INSTAPAY"}
              onChange={() => onPaymentMethodChange("INSTAPAY")}
            />
            <span>إنستاباي (انستا)</span>
          </label>
        </div>
        <p className="file-field-hint file-field-hint--spaced">
          عند اختيار فودافون كاش أو إنستاباي يظهر حقل لصور إيصال التحويل أدناه، ويلزم رفع صورة واحدة على الأقل قبل الحفظ.
        </p>
      </div>

      {needsTransferProof ? (
        <ImageFileField
          label="صور التحويل / الإيصال"
          hint="لقطة شاشة أو صور إيصال التحويل (يمكن أكثر من صورة)."
          multiple
          name="transfer_proof"
        />
      ) : null}
    </>
  );
}
