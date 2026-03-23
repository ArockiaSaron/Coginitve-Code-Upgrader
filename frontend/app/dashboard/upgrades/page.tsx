"use client";

import { useEffect, useState } from "react";
import api from "@/lib/api";
import { useRouter } from "next/navigation";

export default function UpgradesPage() {
  const router = useRouter();

  const [projects, setProjects] = useState<any[]>([]);
  const [selectedProject, setSelectedProject] = useState("");

  const [analyses, setAnalyses] = useState<any[]>([]);
  const [runs, setRuns] = useState<any[]>([]);

  // =========================
  // FETCH PROJECTS
  // =========================
  useEffect(() => {
    fetchProjects();
  }, []);

  const fetchProjects = async () => {
    try {
      const res = await api.get("/projects/");
      setProjects(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  // =========================
  // FETCH ANALYSES
  // =========================
  const fetchAnalyses = async (projectId: string) => {
    try {
      const res = await api.get(`/analysis/project/${projectId}`);
      setAnalyses(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  // =========================
  // FETCH RUNS
  // =========================
  const fetchRuns = async (projectId: string) => {
    try {
      const res = await api.get(`/upgrade/project/${projectId}`);
      setRuns(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  // =========================
  // RUN UPGRADE
  // =========================
  const runUpgrade = async (analysisId: string) => {
    try {
      const res = await api.post(`/upgrade/run/${analysisId}`);
      router.push(`/dashboard/progress/${res.data.job_id}`);
    } catch (err: any) {
      alert(err?.response?.data?.detail || "Upgrade failed");
    }
  };

  // =========================
  // RERUN UPGRADE
  // =========================
  const rerunUpgrade = async (analysisId: string) => {
    try {
      const res = await api.post(`/upgrade/rerun/${analysisId}`);
      router.push(`/dashboard/progress/${res.data.job_id}`);
    } catch (err: any) {
      alert(err?.response?.data?.detail || "Re-run failed");
    }
  };

  // =========================
  // DELETE RUN
  // =========================
  const deleteRun = async (runId: string) => {
    if (!confirm("Delete this upgrade run?")) return;

    try {
      await api.delete(`/upgrade/runs/${runId}`);
      fetchRuns(selectedProject);
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div className="p-8 text-white bg-[#0B0F19] min-h-screen">

      {/* HEADER */}
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold">Upgrades</h1>

        <button
          onClick={() => router.push("/dashboard")}
          className="px-4 py-2 border border-gray-700 rounded"
        >
          ← Back to Dashboard
        </button>
      </div>

      {/* SELECT PROJECT */}
      <div className="mb-6">
        <select
          value={selectedProject}
          onChange={(e) => {
            const projectId = e.target.value;
            setSelectedProject(projectId);
            fetchAnalyses(projectId);
            fetchRuns(projectId);
          }}
          className="px-4 py-2 bg-[#111827] border border-gray-700 rounded"
        >
          <option value="">Select Project</option>

          {projects.map((p) => (
            <option key={p.id} value={p.id}>
              {p.name}
            </option>
          ))}
        </select>
      </div>

      {/* ANALYSES (RUN UPGRADE) */}
      <div className="mb-8">

        <h2 className="text-xl mb-4">Run Upgrade</h2>

        <div className="space-y-3">
          {analyses.map((a) => (
            <div
              key={a.id}
              className="p-4 bg-[#111827] rounded flex justify-between"
            >
              <div>
                <p>ID: {a.id}</p>
                <p className="text-sm text-gray-400">
                  Risk: {a.risk_score} | Debt: {a.tech_debt_score}
                </p>
              </div>

              <button
                onClick={() => runUpgrade(a.id)}
                className="px-3 py-1 bg-indigo-600 rounded"
              >
                Upgrade
              </button>
            </div>
          ))}
        </div>

      </div>

      {/* RUN HISTORY */}
      <div>

        <h2 className="text-xl mb-4">Upgrade Runs</h2>

        {runs.length === 0 && selectedProject && (
          <p className="text-gray-400">No upgrade runs</p>
        )}

        <div className="space-y-4">
          {runs.map((r) => (
            <div
              key={r.id}
              className="p-4 bg-[#111827] rounded flex justify-between items-center"
            >
              <div>
                <p>Run ID: {r.id}</p>
                <p className="text-sm text-gray-400">
                  Analysis: {r.analysis_id}
                </p>
                <p className="text-xs text-gray-500">
                  {new Date(r.created_at).toLocaleString()}
                </p>
              </div>

              <div className="flex gap-2">

                <button
                  onClick={() =>
                    router.push(`/dashboard/upgrade/result/${r.id}`)
                  }
                  className="px-3 py-1 bg-indigo-600 rounded"
                >
                  View
                </button>

                <button
                  onClick={() => rerunUpgrade(r.analysis_id)}
                  className="px-3 py-1 bg-yellow-600 rounded"
                >
                  Re-run
                </button>

                <button
                  onClick={() => deleteRun(r.id)}
                  className="px-3 py-1 bg-red-600 rounded"
                >
                  Delete
                </button>

              </div>
            </div>
          ))}
        </div>

      </div>

    </div>
  );
}