"use client";

import { useState } from "react";
import axios from "axios";
import { QRCodeCanvas } from "qrcode.react";
import toast from "react-hot-toast";

export default function LinkForm() {
  const [url, setUrl] = useState("");
  const [shortUrl, setShortUrl] = useState("");
  const [loading, setLoading] = useState(false);

  const createLink = async () => {
    if (!url) {
      toast.error("Please enter a URL");
      return;
    }

    try {
      setLoading(true);
      toast.loading("Creating short link...", { id: "create" });

      const res = await axios.post(`${process.env.NEXT_PUBLIC_API}/shorten`, {
        original_url: url,
      });

      setShortUrl(res.data.short_url);

      toast.success("Short link created!", { id: "create" });
    } catch (err) {
      toast.error("Failed to create short link", { id: "create" });
    } finally {
      setLoading(false);
    }
  };

  const copyLink = () => {
    navigator.clipboard.writeText(shortUrl);
    toast.success("Link copied to clipboard!");
  };

  return (
    <div className="bg-white/10 backdrop-blur-lg shadow-xl border border-white/20 p-8 rounded-2xl w-full max-w-xl">
      <h2 className="text-white text-xl font-semibold mb-6 text-center">
        Paste Your Long URL
      </h2>

      <input
        className="w-full p-3 rounded-lg bg-slate-900 border border-gray-600 text-white outline-none focus:border-blue-500"
        placeholder="https://example.com/very/long/url"
        value={url}
        onChange={(e) => setUrl(e.target.value)}
      />

      <button
        onClick={createLink}
        className="w-full mt-4 bg-blue-600 hover:bg-blue-700 transition text-white p-3 rounded-lg font-semibold">
        {loading ? "Creating..." : "Shorten Link"}
      </button>

      {shortUrl && (
        <div className="mt-8 text-center">
          <p className="text-green-400 font-semibold break-all mb-4">
            {shortUrl}
          </p>

          <button
            onClick={copyLink}
            className="bg-slate-700 hover:bg-slate-600 text-white px-4 py-2 rounded-lg mb-4">
            Copy Link
          </button>

          <div className="flex justify-center bg-white p-4 rounded-xl w-fit mx-auto">
            <QRCodeCanvas value={shortUrl} size={200} />
          </div>
        </div>
      )}
    </div>
  );
}
