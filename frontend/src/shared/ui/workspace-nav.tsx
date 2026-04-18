"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useMemo, useState } from "react";

type ThemeMode = "light" | "dark" | "system";

const navTree = [
  {
    section: "لوحة القيادة",
    items: [{ href: "/overview", label: "النظرة العامة", note: "مؤشرات المصنع الرئيسية" }],
  },
  {
    section: "التجارة والعمليات",
    items: [
      {
        href: "/sales",
        label: "المبيعات",
        note: "عروض الأسعار، الأوامر والفواتير",
        children: [
          { href: "/sales", label: "نظرة عامة" },
          { href: "/sales/orders", label: "أوامر البيع" },
          { href: "/sales/orders/new", label: "أمر بيع جديد" },
          { href: "/sales/invoices", label: "فواتير المبيعات" },
          { href: "/sales/invoices/new", label: "فاتورة مبيعات جديدة" },
        ],
      },
      {
        href: "/procurement",
        label: "المشتريات",
        note: "من الطلب للترسية وأمر الشراء",
        children: [
          { href: "/procurement", label: "نظرة عامة" },
          { href: "/procurement/orders", label: "أوامر الشراء" },
          { href: "/procurement/orders/new", label: "أمر شراء جديد" },
        ],
      },
    ],
  },
  {
    section: "التصنيع واللوجستيات",
    items: [
      {
        href: "/operations",
        label: "العمليات والتصنيع",
        note: "أوامر الإنتاج والصرف",
        children: [
          { href: "/operations", label: "نظرة عامة" },
        ],
      },
      {
        href: "/inventory",
        label: "المخازن",
        note: "الحركة المخزنية والأرصدة",
        children: [
          { href: "/inventory", label: "نظرة عامة" },
        ],
      },
      {
        href: "/logistics",
        label: "الشحن والتوزيع",
        note: "إدارة الشحنات وخطوط التوزيع",
        children: [
          { href: "/logistics", label: "نظرة عامة" },
          { href: "/logistics/shipping-orders", label: "أوامر الشحن" },
        ],
      },
    ],
  },
  {
    section: "الحسابات والإدارة",
    items: [
      {
        href: "/finance",
        label: "المالية والتكاليف",
        note: "الترحيل والرقابة المحاسبية",
        children: [
          { href: "/finance", label: "نظرة عامة" },
        ],
      },
      {
        href: "/hr",
        label: "شئون العاملين",
        note: "بيانات الموظفين والرواتب",
        children: [
          { href: "/hr", label: "نظرة عامة" },
          { href: "/hr/employees", label: "الموظفون" },
        ],
      },
      {
        href: "/master-data",
        label: "البيانات الأساسية",
        note: "الأصناف، الموردين والعملاء",
        children: [
          { href: "/master-data", label: "نظرة عامة" },
        ],
      },
    ],
  },
];

function resolveSystemTheme() {
  if (typeof window === "undefined") return "light";
  return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
}

function NavItem({
  link,
  pathname,
  collapsed,
}: {
  link: any;
  pathname: string;
  collapsed: boolean;
}) {
  const [isExpanded, setIsExpanded] = useState(pathname.startsWith(link.href));
  const active = pathname === link.href || (link.children && pathname.startsWith(link.href) && pathname !== link.href);

  const hasChildren = link.children && link.children.length > 0;

  return (
    <div className={`nav-item-wrapper ${isExpanded ? "is-expanded" : ""}`}>
      <div className={`workspace-nav__link ${active ? "is-active" : ""}`}>
        <Link href={link.href} title={link.label} className="nav-item-main">
          <span>{link.label}</span>
          {!collapsed && link.note ? <small>{link.note}</small> : null}
        </Link>
        {hasChildren && !collapsed && (
          <button
            type="button"
            className="nav-item-toggle"
            onClick={(e) => {
              e.preventDefault();
              setIsExpanded(!isExpanded);
            }}
            aria-label="Toggle sub-menu"
          >
            <svg
              width="16"
              height="16"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth="2"
              strokeLinecap="round"
              strokeLinejoin="round"
              style={{
                transform: isExpanded ? "rotate(180deg)" : "rotate(0deg)",
                transition: "transform 0.2s",
              }}
            >
              <polyline points="6 9 12 15 18 9"></polyline>
            </svg>
          </button>
        )}
      </div>

      {hasChildren && !collapsed && isExpanded && (
        <div className="workspace-nav__sublinks">
          {link.children.map((child: any) => {
            const childActive = pathname === child.href;
            return (
              <Link
                key={child.href}
                href={child.href}
                className={`workspace-nav__sublink ${childActive ? "is-active" : ""}`}
              >
                {child.label}
              </Link>
            );
          })}
        </div>
      )}
    </div>
  );
}

export function WorkspaceNav() {
  const pathname = usePathname();
  const [collapsed, setCollapsed] = useState(false);
  const [open, setOpen] = useState(false);
  const [themeMode, setThemeMode] = useState<ThemeMode>("system");

  const effectiveTheme = useMemo(
    () => (themeMode === "system" ? resolveSystemTheme() : themeMode),
    [themeMode],
  );

  useEffect(() => {
    const saved = window.localStorage.getItem("langry-theme") as ThemeMode | null;
    if (saved === "light" || saved === "dark" || saved === "system") {
      setThemeMode(saved);
    }
  }, []);

  useEffect(() => {
    window.localStorage.setItem("langry-theme", themeMode);
    document.documentElement.setAttribute("data-theme", effectiveTheme);
  }, [themeMode, effectiveTheme]);

  useEffect(() => {
    if (themeMode !== "system") return;
    const query = window.matchMedia("(prefers-color-scheme: dark)");
    const onChange = () => {
      document.documentElement.setAttribute("data-theme", resolveSystemTheme());
    };
    query.addEventListener("change", onChange);
    return () => query.removeEventListener("change", onChange);
  }, [themeMode]);

  useEffect(() => {
    setOpen(false);
  }, [pathname]);

  return (
    <>
      <button
        className="nav-toggle-mobile"
        type="button"
        onClick={() => setOpen((value) => !value)}
        aria-label="فتح قائمة التنقل"
      >
        {open ? "اغلاق القائمة" : "القائمة"}
      </button>
      <button
        type="button"
        aria-label="اغلاق القائمة"
        className={`workspace-overlay ${open ? "is-open" : ""}`}
        onClick={() => setOpen(false)}
      />
      <aside className={`workspace-nav ${collapsed ? "is-collapsed" : ""} ${open ? "is-open" : ""}`}>
        <div className="workspace-nav__top">
          <div className="workspace-nav__brand">
            <div className="workspace-nav__mark">LG</div>
            {!collapsed ? (
              <div>
                <div className="workspace-nav__name">لانجري ERP</div>
                <div className="workspace-nav__sub">لوحة إدارة المصنع</div>
              </div>
            ) : null}
          </div>

          <div className="workspace-nav__actions">
            <button
              type="button"
              className="ghost-btn"
              onClick={() => setCollapsed((value) => !value)}
              aria-label="طي القائمة الجانبية"
            >
              {collapsed ? "توسيع" : "طي"}
            </button>
          </div>
        </div>

        <nav className="workspace-nav__groups">
          {navTree.map((group) => (
            <section key={group.section} className="workspace-nav__group">
              {!collapsed ? <h4>{group.section}</h4> : null}
              <div className="workspace-nav__links">
                {group.items.map((link) => (
                  <NavItem
                    key={link.href}
                    link={link}
                    pathname={pathname}
                    collapsed={collapsed}
                  />
                ))}
              </div>
            </section>
          ))}
        </nav>

        <div className="workspace-nav__footer">
          {!collapsed ? (
            <>
              <div className="theme-switch">
                <button
                  type="button"
                  className={themeMode === "light" ? "is-selected" : ""}
                  onClick={() => setThemeMode("light")}
                >
                  لايت
                </button>
                <button
                  type="button"
                  className={themeMode === "dark" ? "is-selected" : ""}
                  onClick={() => setThemeMode("dark")}
                >
                  دارك
                </button>
                <button
                  type="button"
                  className={themeMode === "system" ? "is-selected" : ""}
                  onClick={() => setThemeMode("system")}
                >
                  سيستم
                </button>
              </div>
              <p>تنقل أسرع، مصطلحات أوضح، ولوحة تشغيل مريحة للفريق.</p>
            </>
          ) : (
            <div className="dot-indicator" title={`الوضع الحالي: ${effectiveTheme}`} />
          )}
        </div>
      </aside>
    </>
  );
}
