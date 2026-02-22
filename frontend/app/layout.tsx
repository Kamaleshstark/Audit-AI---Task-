import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Audit AI - Call Quality Assurance Platform",
  description: "Enterprise-grade speech intelligence for automated call QA and compliance audits",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className="antialiased">{children}</body>
    </html>
  );
}
