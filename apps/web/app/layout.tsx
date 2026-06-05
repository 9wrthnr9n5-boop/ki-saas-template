import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "KI SaaS Template",
  description: "Reusable starter for KI-supported SaaS projects.",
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
