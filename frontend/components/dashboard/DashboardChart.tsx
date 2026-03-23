"use client";

import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  Legend,
} from "recharts";

// ✅ Custom Tooltip
function CustomTooltip({ active, payload, label }: any) {
  if (active && payload && payload.length) {
    return (
      <div className="bg-[#0B0F19] border border-gray-700 p-3 rounded-lg text-sm shadow-lg">
        <p className="text-gray-400 mb-1">{label}</p>
        <p className="text-blue-400">Debt: {payload[0].value}</p>
        <p className="text-indigo-400">Risk: {payload[1].value}</p>
      </div>
    );
  }

  return null;
}

export default function DashboardChart({ data }: { data: any[] }) {
  return (
    <div className="p-6 bg-[#111827] rounded-xl border border-gray-800">
      <h3 className="mb-4 text-lg font-semibold">Project Analysis Trends</h3>

      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={data}>
          <XAxis dataKey="date" stroke="#9CA3AF" />
          <YAxis stroke="#9CA3AF" />
          <Tooltip content={<CustomTooltip />} />
          <Legend />

          {/* Debt */}
          <Line
            type="monotone"
            dataKey="debt"
            stroke="#3B82F6"
            strokeWidth={2}
          />

          {/* Risk */}
          <Line
            type="monotone"
            dataKey="risk"
            stroke="#8B5CF6"
            strokeWidth={2}
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}