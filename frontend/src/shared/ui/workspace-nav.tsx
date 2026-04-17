import Link from "next/link";

const links = [
  { href: "/overview", label: "Overview", note: "Operational pulse" },
  { href: "/procurement", label: "Procurement", note: "PR to PO control" },
  { href: "/operations", label: "Operations", note: "Factory execution" },
  { href: "/finance", label: "Finance", note: "Posting visibility" },
];

export function WorkspaceNav() {
  return (
    <aside className="workspace-nav">
      <div className="workspace-nav__brand">
        <div className="workspace-nav__mark">LG</div>
        <div>
          <div className="workspace-nav__name">Langry ERP</div>
          <div className="workspace-nav__sub">Factory command surface</div>
        </div>
      </div>
      <nav className="workspace-nav__links">
        {links.map((link) => (
          <Link key={link.href} className="workspace-nav__link" href={link.href}>
            <span>{link.label}</span>
            <small>{link.note}</small>
          </Link>
        ))}
      </nav>
      <div className="workspace-nav__footer">
        Architecture-first UI built for procurement discipline, shop-floor clarity,
        and audit visibility.
      </div>
    </aside>
  );
}
