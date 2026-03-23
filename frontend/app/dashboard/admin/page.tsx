"use client";

import { useEffect, useState } from "react";
import api from "@/lib/api";

export default function AdminDashboard() {
  const [stats, setStats] = useState<any>(null);

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    const res = await api.get("/admin/system-dashboard");
    setStats(res.data);
  };

  if (!stats) return <p>Loading...</p>;

  return (
    <div>

      <div className="grid grid-cols-2 md:grid-cols-3 gap-4">

        {Object.entries(stats).map(([key, value]: any) => (
          <div
            key={key}
            className="bg-white/5 backdrop-blur-lg p-5 rounded-2xl border border-white/10 shadow-lg hover:scale-[1.02] transition"
          >
            <p className="text-gray-400 text-sm">{key}</p>
            <p className="text-2xl font-bold">{value}</p>
          </div>
        ))}

      </div>

    </div>
  );
}