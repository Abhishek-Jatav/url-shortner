"use client";

import { useEffect, useState } from "react";
import axios from "axios";
import toast from "react-hot-toast";

export default function Dashboard() {
  const [links, setLinks] = useState<any[]>([]);

  const baseURL = process.env.NEXT_PUBLIC_API;

  useEffect(() => {
    const fetchLinks = async () => {
      try {
        const res = await axios.get(`${baseURL}/links`);
        setLinks(res.data);

        toast.success("Links loaded successfully");
      } catch (err) {
        toast.error("Failed to load links");
      }
    };

    fetchLinks();
  }, [baseURL]);

  const copyShortLink = (shortCode: string) => {
    const url = `${baseURL}/${shortCode}`;
    navigator.clipboard.writeText(url);
    toast.success("Short URL copied!");
  };

  return (
    <div className="min-h-screen bg-slate-900 text-white p-10">
      <h1 className="text-4xl font-bold mb-10">URL Dashboard</h1>

      <div className="bg-white/10 backdrop-blur-lg rounded-xl overflow-hidden border border-white/20">
        <table className="w-full">
          <thead className="bg-slate-800 text-gray-300">
            <tr>
              <th className="p-4 text-left">Short URL</th>
              <th className="p-4 text-left">Original URL</th>
              <th className="p-4 text-left">Created</th>
              <th className="p-4 text-left">Analytics</th>
              <th className="p-4 text-left">Actions</th>
            </tr>
          </thead>

          <tbody>
            {links.map((link, index) => {
              const shortUrl = `${baseURL}/${link.short_code}`;

              return (
                <tr
                  key={index}
                  className="border-t border-gray-700 hover:bg-slate-800 transition">
                  <td className="p-4 font-semibold">
                    <a
                      href={shortUrl}
                      target="_blank"
                      className="text-blue-400 hover:underline">
                      {shortUrl}
                    </a>
                  </td>

                  <td className="p-4">
                    <a
                      href={link.original_url}
                      target="_blank"
                      className="text-green-400 hover:underline">
                      {link.original_url}
                    </a>
                  </td>

                  <td className="p-4 text-gray-400">
                    {new Date(link.created_at).toLocaleDateString()}
                  </td>

                  <td className="p-4">
                    <a
                      href={`/analytics/${link.short_code}`}
                      className="bg-purple-600 hover:bg-purple-700 text-white px-4 py-2 rounded-lg">
                      View
                    </a>
                  </td>

                  <td className="p-4">
                    <button
                      onClick={() => copyShortLink(link.short_code)}
                      className="bg-slate-700 hover:bg-slate-600 px-3 py-2 rounded-lg text-sm">
                      Copy
                    </button>
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
}
