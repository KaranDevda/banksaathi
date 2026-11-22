import "./globals.css";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "BankSaathi",
  description: "Indian banking answers in English, Hindi and Hinglish — cited from official RBI, NPCI and DICGC documents.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="bg-slate-50 text-slate-900 min-h-screen flex flex-col">
        <header className="border-b bg-white">
          <div className="max-w-5xl mx-auto px-4 py-3 flex items-center justify-between">
            <a href="/" className="font-semibold text-lg">🏦 BankSaathi</a>
            <a href="/how-it-works" className="text-sm text-blue-700 hover:underline">How it works</a>
          </div>
        </header>
        <main className="flex-1">{children}</main>
        <footer className="border-t bg-white text-xs text-slate-500 text-center p-3">
          General information only, from official RBI/NPCI/DICGC documents. Not financial or legal advice.
        </footer>
      </body>
    </html>
  );
}
