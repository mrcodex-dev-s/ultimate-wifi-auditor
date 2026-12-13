
import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "ULTIMATE WiFi Auditor",
  description: "Wi-Fi Security Auditing Framework",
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
