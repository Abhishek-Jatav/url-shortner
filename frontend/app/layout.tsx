import "./globals.css";
import { Toaster } from "react-hot-toast";

export const metadata = {
  title: "Smart URL Shortener",
  description: "Shorten links and track analytics",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>
        {children}

        <Toaster
          position="top-right"
          toastOptions={{
            style: {
              background: "#1e293b",
              color: "#fff",
              border: "1px solid #334155",
            },
          }}
        />
      </body>
    </html>
  );
}
