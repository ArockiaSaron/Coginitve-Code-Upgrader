"use client";

import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import api from "@/lib/api";
import { useAuthStore } from "@/store/authStore";
import DiagramViewer from "@/components/dashboard/DiagramViewer";

export default function ResultPage() {
  const { analysis_id } = useParams();
  const router = useRouter();

  const user = useAuthStore((state) => state.user);

  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [aiLoading, setAiLoading] = useState(false);
  const [message, setMessage] = useState("");

  // 🔒 Protect
  useEffect(() => {
    if (!user) router.replace("/login");
  }, [user]);

  // 📊 Fetch
  useEffect(() => {
    if (analysis_id) fetchResult();
  }, [analysis_id]);

  const fetchResult = async () => {
    try {
      setLoading(true);
      const res = await api.get(`/analysis/${analysis_id}`);
      setData(res.data);
    } catch (err) {
      console.error(err);
      setMessage("Failed to load analysis");
    } finally {
      setLoading(false);
    }
  };

  // 🤖 Retry AI
  const handleRetryAI = async () => {
    setAiLoading(true);
    setMessage("");

    try {
      const res = await api.post(`/ai/retry/${analysis_id}`);
      const response = res?.data;

      if (response?.error === "AI_UNAVAILABLE") {
        setMessage("⚠️ AI model is not running. Start it and retry.");
        return;
      }

      if (!response?.job_id) {
        setMessage("Failed to start AI retry");
        return;
      }

      router.push(`/dashboard/progress/${response.job_id}`);

    } catch (err: any) {
      const errorData = err?.response?.data;

      if (errorData?.error === "AI_UNAVAILABLE") {
        setMessage("⚠️ AI model is not running.");
      } else {
        setMessage("AI retry failed.");
      }
    } finally {
      setAiLoading(false);
    }
  };

  if (!user) return null;

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center text-white">
        Loading...
      </div>
    );
  }

  const metrics = data.metrics;

  // ✅ AI status detection
  const aiUnavailable =
    !metrics?.ai_architecture ||
    metrics?.ai_status?.architecture === "unavailable";

  // ✅ Safe JSON parser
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

  // 🎯 Risk color
  const riskColor = (risk: string) => {
    if (!risk) return "bg-gray-600";

    const r = risk.toLowerCase();

    if (r.includes("no") || r.includes("low")) return "bg-green-500";
    if (r.includes("medium")) return "bg-yellow-500";
    if (r.includes("high")) return "bg-red-500";

    return "bg-gray-500";
  };

  return (
    <div className="min-h-screen bg-[#0B0F19] text-white p-8">

      {/* BACK */}
      <button
        onClick={() => router.push("/dashboard/analyses")}
        className="mb-6 px-4 py-2 border border-gray-700 rounded-md hover:bg-gray-800"
      >
        ← Back
      </button>

      <h1 className="text-3xl font-bold mb-8">Analysis Results</h1>

      {/* SCORES */}
      <div className="grid md:grid-cols-2 gap-6 mb-6">
        <ScoreCard title="Risk Score" value={data.risk_score} color="text-indigo-400" />
        <ScoreCard title="Tech Debt" value={data.tech_debt_score} color="text-purple-400" />
      </div>

      {/* 🚀 UPGRADE BUTTON (ONLY IF AI READY) */}
      {!aiUnavailable && (
        <div className="mb-8">
          <button
            onClick={async () => {
              try {
                const res = await api.post(`/upgrade/run/${analysis_id}`);

                if (res.data?.detail) {
                  setMessage("⚠️ AI model not running");
                  return;
                }

                router.push(`/dashboard/progress/${res.data.job_id}`);

              } catch {
                setMessage("Upgrade failed");
              }
            }}
            className="px-6 py-3 bg-indigo-600 rounded-lg hover:bg-indigo-700 transition"
          >
            🚀 Run Upgrade
          </button>
        </div>
      )}

      {/* AI RETRY */}
      {aiUnavailable && (
        <div className="mb-6 p-4 bg-yellow-900/30 border border-yellow-500 rounded-lg">
          <p className="text-yellow-400 mb-2">
            AI analysis not available
          </p>

          <button
            onClick={handleRetryAI}
            disabled={aiLoading}
            className="px-4 py-2 bg-yellow-600 rounded-md hover:bg-yellow-700"
          >
            {aiLoading ? "Retrying..." : "Retry AI"}
          </button>
        </div>
      )}

      {message && (
        <p className="mb-6 text-red-400">{message}</p>
      )}

      {/* METRICS */}
      <div className="bg-[#111827] p-6 rounded-xl mb-8">
        <h2 className="text-xl font-semibold mb-6">Project Metrics</h2>

        <p>Files: {metrics.files}</p>
        <button
          onClick={() => router.push(`/dashboard/analysis/files/${analysis_id}`)}
          className="mb-6 px-4 py-2 bg-indigo-600 rounded"
        >
          View Project Files
        </button>
        <p>Complexity: {metrics.complexity}</p>
        <p>Difficulty: {metrics.difficulty}</p>
      </div>

      {/* DIAGRAMS */}
      <div className="space-y-6 mb-8">
        <Section title="Architecture Diagram">
          <DiagramViewer chart={metrics.architecture_diagram} />
        </Section>

        <Section title="Dependency Graph">
          <DiagramViewer chart={metrics.dependency_graph} />
        </Section>
      </div>

      {/* AI INSIGHTS */}
      {!aiUnavailable && (
        <div className="bg-[#111827] p-6 rounded-xl">
          <h2 className="text-lg font-semibold mb-6">AI Insights</h2>

          <InsightBlock title="Architecture" text={metrics.ai_architecture} />
          <InsightBlock title="Security" text={metrics.ai_security} />

          {/* RISK BADGE */}
          <div className="mb-6">
            <p className="text-gray-400 mb-2">Risk</p>
            <span className={`px-3 py-1 rounded-full text-sm ${riskColor(metrics.ai_risk)}`}>
              {metrics.ai_risk}
            </span>
          </div>

          {/* 🚀 MIGRATION ACTIONS */}
          {migration?.actions && (
            <div className="mb-8">
              <p className="text-gray-400 mb-3">Migration Actions</p>

              <div className="grid md:grid-cols-2 gap-4">
                {migration.actions.map((a: string, i: number) => (
                  <div
                    key={i}
                    className="bg-black p-4 rounded-lg border border-gray-700 hover:border-indigo-500 transition"
                  >
                    ⚡ {a}
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* 📊 IMPACT */}
          {impact && (
            <div>
              <p className="text-gray-400 mb-3">Predicted Impact</p>

              <div className="grid md:grid-cols-3 gap-4">
                <ImpactCard label="Risk Level" value={impact.risk_level} />
                <ImpactCard label="Structural Impact" value={impact.structural_impact} />
                <ImpactCard label="Summary" value={impact.summary} full />
              </div>
            </div>
          )}

        </div>
      )}

    </div>
  );
}

/* COMPONENTS */

function ScoreCard({ title, value, color }: any) {
  return (
    <div className="p-6 bg-[#111827] rounded-xl">
      <p className="text-gray-400">{title}</p>
      <p className={`text-4xl font-bold ${color}`}>{value}</p>
    </div>
  );
}

function Section({ title, children }: any) {
  return (
    <div className="bg-[#111827] p-6 rounded-xl">
      <h2 className="text-lg font-semibold mb-4">{title}</h2>
      {children}
    </div>
  );
}

function InsightBlock({ title, text }: any) {
  if (!text) return null;

  return (
    <div className="mb-6">
      <p className="text-gray-400 mb-2">AI {title}</p>
      <div className="bg-black p-4 rounded-lg border border-gray-700">
        {text}
      </div>
    </div>
  );
}

function ImpactCard({ label, value, full }: any) {
  const getColor = (val: string) => {
    if (!val) return "text-gray-400";

    const v = val.toLowerCase();

    if (v.includes("low")) return "text-green-400";
    if (v.includes("medium")) return "text-yellow-400";
    if (v.includes("high")) return "text-red-400";

    return "text-gray-300";
  };

  return (
    <div className={`bg-black p-4 rounded-lg border border-gray-700 ${full ? "md:col-span-3" : ""}`}>
      <p className="text-gray-400 text-sm">{label}</p>
      <p className={`font-semibold ${getColor(value)}`}>
        {value}
      </p>
    </div>
  );
}