import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Langry ERP Workspace",
  description: "Professional operational workspace for procurement, operations, and finance.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
