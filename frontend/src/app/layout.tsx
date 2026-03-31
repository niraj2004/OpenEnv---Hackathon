import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "GeoMind — AI Academic Assistant",
  description:
    "AI Virtual Assistant for Academic, Faculty & Student Information Intelligence. Get instant answers about grades, attendance, fees, library, and placements.",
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
