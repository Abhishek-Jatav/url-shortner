"use client";

import { useEffect, useState } from "react";
import axios from "axios";
import { useParams } from "next/navigation";
import toast from "react-hot-toast";
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  PieChart,
  Pie,
  Cell,
} from "recharts";

export default function AnalyticsPage() {
  const params = useParams();
  const code = params.code;

  const [total, setTotal] = useState(0);
  const [daily, setDaily] = useState([]);
  const [devices, setDevices] = useState([]);

  useEffect(() => {
    const fetchAnalytics = async () => {
      try {
        const totalRes = await axios.get(
          `${process.env.NEXT_PUBLIC_API}/analytics/${code}`,
        );

        const dailyRes = await axios.get(
          `${process.env.NEXT_PUBLIC_API}/analytics/${code}/daily`,
        );

        const deviceRes = await axios.get(
          `${process.env.NEXT_PUBLIC_API}/analytics/${code}/devices`,
        );

        setTotal(totalRes.data.total_clicks);
        setDaily(dailyRes.data);
        setDevices(deviceRes.data);

        toast.success("Analytics loaded");
      } catch {
        toast.error("Failed to load analytics");
      }
    };

    fetchAnalytics();
  }, [code]);

  return (
    <div className="min-h-screen bg-slate-900 text-white p-10">
      <h1 className="text-4xl font-bold mb-6">Analytics: {code}</h1>

      <p className="text-xl mb-10 text-green-400">Total Clicks: {total}</p>

      <div className="grid md:grid-cols-2 gap-10">
        <div className="bg-white/10 p-6 rounded-xl border border-white/20">
          <h2 className="mb-4 font-semibold">Clicks Per Day</h2>

          <LineChart width={500} height={300} data={daily}>
            <XAxis dataKey="date" />
            <YAxis />
            <Tooltip />
            <Line type="monotone" dataKey="clicks" stroke="#3b82f6" />
          </LineChart>
        </div>

        <div className="bg-white/10 p-6 rounded-xl border border-white/20">
          <h2 className="mb-4 font-semibold">Device Distribution</h2>

          <PieChart width={400} height={300}>
            <Pie
              data={devices}
              dataKey="clicks"
              nameKey="device"
              cx="50%"
              cy="50%"
              outerRadius={100}>
              {devices.map((entry: any, index) => (
                <Cell key={index} />
              ))}
            </Pie>
            <Tooltip />
          </PieChart>
        </div>
      </div>
    </div>
  );
}
