import LinkForm from "./components/LinkForm";
import Link from "next/link";

export default function Home() {
  return (
    <main className="min-h-screen bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 flex flex-col items-center justify-center px-6">
      <div className="text-center mb-10">
        <h1 className="text-5xl font-bold text-white mb-4">
          Smart URL Shortener
        </h1>

        <p className="text-gray-300 max-w-xl">
          Shorten your long links instantly and track powerful analytics.
        </p>

        <div className="flex gap-4 justify-center mt-6">
          <Link
            href="/dashboard"
            className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-lg transition">
            Dashboard
          </Link>

          <Link
            href="https://nexabuild-abhishek-jatav.netlify.app/"
            target="_blank"
            className="border border-gray-400 text-gray-200 px-6 py-3 rounded-lg hover:bg-gray-700 transition">
            Portfolio
          </Link>
        </div>
      </div>

      <LinkForm />
    </main>
  );
}
