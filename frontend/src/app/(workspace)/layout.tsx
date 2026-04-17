import { WorkspaceNav } from "@/shared/ui/workspace-nav";

export default function WorkspaceLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <div className="workspace-shell">
      <WorkspaceNav />
      <main className="workspace-main">{children}</main>
    </div>
  );
}
