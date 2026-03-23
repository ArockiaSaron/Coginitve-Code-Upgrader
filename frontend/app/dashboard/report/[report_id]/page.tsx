"use client";

import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import api from "@/lib/api";

export default function ReportPage() {
  const { report_id } = useParams();
  const router = useRouter();

  const [data, setData] = useState<any>(null);

  useEffect(() => {
    fetchReport();
  }, []);

  const fetchReport = async () => {
    try {
      const res = await api.get(`/reports/${report_id}`);
      setData(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  // ✅ CLEAN PDF DOWNLOAD
  const handleDownloadPDF = () => {
    const project_id = data?.project_id;
    const analysis_id = data?.content?.analysis_id;

    const run_id = localStorage.getItem("run_id");

    if (!run_id) {
      alert("Run ID missing. Open upgrade result first.");
      return;
    }

    window.open(
      `http://localhost:8000/pdf/download?project_id=${project_id}&analysis_id=${analysis_id}&run_id=${run_id}`,
      "_blank"
    );
  };

  if (!data) {
    return <div className="p-8 text-white">Loading...</div>;
  }

  const metrics = data.content.metrics;

  const parse = (val: any) => {
    if (typeof val === "string") {
      try {
        return JSON.parse(val);
      } catch {
        return val;
      }
    }
    return val;
  };

  const migration = parse(metrics.migration_plan);
  const impact = parse(metrics.predicted_impact);

  return (
    <div className="min-h-screen bg-[#0B0F19] text-white p-6">

      {/* 🔥 TWO BACK BUTTONS */}
      <div className="flex gap-3 mb-6">

        <button
          onClick={() => router.push("/dashboard/reports")}
          className="px-4 py-2 bg-gray-700 rounded"
        >
          ← Reports
        </button>

        <button
          onClick={() => router.push("/dashboard")}
          className="px-4 py-2 border border-gray-700 rounded"
        >
          Dashboard
        </button>

      </div>

      <h1 className="text-3xl font-bold mb-6">Report</h1>

      <button
        onClick={handleDownloadPDF}
        className="mb-6 px-4 py-2 bg-green-600 rounded"
      >
        ⬇ Download PDF
      </button>

      <div className="bg-[#111827] p-6 rounded-lg mb-6">
        <p>Files: {metrics.files}</p>
        <p>Complexity: {metrics.complexity}</p>
        <p>Difficulty: {metrics.difficulty}</p>
      </div>

      <div className="bg-[#111827] p-6 rounded-lg mb-6">
        <h2 className="mb-4 font-semibold">Dependencies</h2>
        {metrics.dependencies.map((d: string, i: number) => (
          <div key={i}>• {d}</div>
        ))}
      </div>

      <div className="bg-[#111827] p-6 rounded-lg mb-6">
        <h2 className="mb-4 font-semibold">Architecture</h2>
        <p>Type: {metrics.architecture?.type}</p>

        {Object.entries(metrics.architecture?.distribution || {}).map(
          ([key, val]: any) => (
            <p key={key}>
              {key}: {val}
            </p>
          )
        )}
      </div>

      <div className="bg-[#111827] p-6 rounded-lg mb-6">
        <p className="mb-2">Architecture:</p>
        <p>{metrics.ai_architecture}</p>

        <p className="mt-4 mb-2">Security:</p>
        <p>{metrics.ai_security}</p>

        <p className="mt-4 mb-2">Risk:</p>
        <p>{metrics.ai_risk}</p>
      </div>

      {migration?.actions && (
        <div className="bg-[#111827] p-6 rounded-lg mb-6">
          <h2 className="mb-4 font-semibold">Migration Plan</h2>
          {migration.actions.map((a: string, i: number) => (
            <div key={i}>⚡ {a}</div>
          ))}
        </div>
      )}

      {impact && (
        <div className="bg-[#111827] p-6 rounded-lg">
          <h2 className="mb-4 font-semibold">Predicted Impact</h2>
          <p>Risk Level: {impact.risk_level}</p>
          <p>Structural Impact: {impact.structural_impact}</p>
          <p className="mt-3">{impact.summary}</p>
        </div>
      )}

    </div>
  );
}