"use client";

import { useCallback, useEffect, useId, useRef, useState } from "react";

type ImageFileFieldProps = {
  label: string;
  hint?: string;
  multiple?: boolean;
  accept?: string;
  disabled?: boolean;
  required?: boolean;
  name?: string;
};

export function ImageFileField({
  label,
  hint,
  multiple = false,
  accept = "image/jpeg,image/png,image/webp",
  disabled,
  required,
  name,
}: ImageFileFieldProps) {
  const inputId = useId();
  const objectUrlsRef = useRef<string[]>([]);
  const [previews, setPreviews] = useState<string[]>([]);
  const [fileSummary, setFileSummary] = useState<string>("لم يتم اختيار ملفات بعد");

  const revokeUrls = useCallback((urls: string[]) => {
    urls.forEach((u) => URL.revokeObjectURL(u));
  }, []);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    revokeUrls(objectUrlsRef.current);
    objectUrlsRef.current = [];
    const files = e.target.files;
    if (!files?.length) {
      setPreviews([]);
      setFileSummary("لم يتم اختيار ملفات بعد");
      return;
    }
    const next = Array.from(files).map((file) => URL.createObjectURL(file));
    objectUrlsRef.current = next;
    setPreviews(next);
    const n = files.length;
    setFileSummary(n === 1 ? `تم اختيار ملف واحد` : `تم اختيار ${n} ملفات`);
  };

  useEffect(
    () => () => {
      revokeUrls(objectUrlsRef.current);
      objectUrlsRef.current = [];
    },
    [revokeUrls],
  );

  return (
    <div className="form-group file-field-block">
      <div className="file-field-label-row">
        <label htmlFor={inputId}>{label}</label>
        <span className="file-field-summary" aria-live="polite">
          {fileSummary}
        </span>
      </div>
      {hint ? <p className="file-field-hint">{hint}</p> : null}
      <div className="file-field-dropzone">
        <input
          id={inputId}
          name={name}
          type="file"
          className="file-field-native-input"
          accept={accept}
          multiple={multiple}
          disabled={disabled}
          required={required}
          onChange={handleChange}
        />
        <label htmlFor={inputId} className="file-field-dropzone-label">
          <span className="file-field-dropzone-title">اختر صوراً من الجهاز</span>
          <span className="file-field-dropzone-sub">PNG، JPG أو WebP — {multiple ? "يمكن تحديد عدة ملفات" : "ملف واحد"}</span>
        </label>
      </div>
      {previews.length > 0 ? (
        <div className="file-field-preview-grid" aria-live="polite">
          {previews.map((src) => (
            <img key={src} src={src} alt="" className="file-field-preview-thumb" />
          ))}
        </div>
      ) : null}
    </div>
  );
}
