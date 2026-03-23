"use client";

import { useEffect, useState } from "react";
import api from "@/lib/api";
import { useRouter } from "next/navigation";

export default function ReportsPage() {
  const router = useRouter();

  const [projects, setProjects] = useState<any[]>([]);
  const [selectedProject, setSelectedProject] = useState("");

  const [analyses, setAnalyses] = useState<any[]>([]);
  const [selectedAnalysis, setSelectedAnalysis] = useState("");

  const [runs, setRuns] = useState<any[]>([]);
  const [selectedRun, setSelectedRun] = useState("");

  const [reports, setReports] = useState<any[]>([]);

  // =========================
  // FETCH PROJECTS
  // =========================
  useEffect(() => {
    fetchProjects();
  }, []);

  const fetchProjects = async () => {
    const res = await api.get("/projects/");
    setProjects(res.data);
  };

  // =========================
  // FETCH ANALYSES
  // =========================
  const fetchAnalyses = async (projectId: string) => {
    const res = await api.get(`/analysis/project/${projectId}`);
    setAnalyses(res.data);
  };

  // =========================
  // FETCH RUNS (IMPORTANT FIX)
  // =========================
  const fetchRuns = async (projectId: string) => {
    const res = await api.get(`/upgrade/project/${projectId}`);
    setRuns(res.data);
  };

  // =========================
  // FETCH REPORTS
  // =========================
  const fetchReports = async (projectId: string) => {
    const res = await api.get(`/reports/project/${projectId}`);
    setReports(res.data);
  };

  // =========================
  // GENERATE REPORT
  // =========================
  const generateReport = async () => {
    if (!selectedProject || !selectedAnalysis || !selectedRun) {
      alert("Select project, analysis and run");
      return;
    }

    try {
      const res = await api.post("/reports/generate", null, {
        params: {
          project_id: selectedProject,
          analysis_id: selectedAnalysis,
          run_id: selectedRun,
        },
      });

      router.push(`/dashboard/progress/${res.data.job_id}`);

    } catch (err: any) {
      alert(err?.response?.data?.detail || "Report failed");
    }
  };

  // =========================
  // DELETE REPORT
  // =========================
  const deleteReport = async (id: string) => {
    await api.delete(`/reports/${id}`);
    fetchReports(selectedProject);
  };

  return (
    <div className="p-8 text-white bg-[#0B0F19] min-h-screen">

      {/* HEADER */}
      <div className="flex justify-between mb-6">
        <h1 className="text-2xl font-bold">Reports</h1>

        <button
          onClick={() => router.push("/dashboard")}
          className="px-4 py-2 border border-gray-700 rounded"
        >
          ← Back to Dashboard
        </button>
      </div>

      {/* PROJECT */}
      <div className="mb-4">
        <select
          value={selectedProject}
          onChange={(e) => {
            const id = e.target.value;
            setSelectedProject(id);

            fetchAnalyses(id);
            fetchRuns(id);
            fetchReports(id);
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

      {/* ANALYSIS */}
      <div className="mb-4">
        <select
          value={selectedAnalysis}
          onChange={(e) => setSelectedAnalysis(e.target.value)}
          className="px-4 py-2 bg-[#111827] border border-gray-700 rounded"
        >
          <option value="">Select Analysis</option>

          {analyses.map((a) => (
            <option key={a.id} value={a.id}>
              {a.id}
            </option>
          ))}
        </select>
      </div>

      {/* RUN (🔥 NEW FIX) */}
      <div className="mb-6">
        <select
          value={selectedRun}
          onChange={(e) => setSelectedRun(e.target.value)}
          className="px-4 py-2 bg-[#111827] border border-gray-700 rounded"
        >
          <option value="">Select Upgrade Run</option>

          {runs.map((r) => (
            <option key={r.id} value={r.id}>
              {r.id}
            </option>
          ))}
        </select>
      </div>

      {/* GENERATE */}
      <div className="mb-6">
        <button
          onClick={generateReport}
          className="px-4 py-2 bg-green-600 rounded"
        >
          Generate Report
        </button>
      </div>

      {/* REPORT LIST */}
      <div className="space-y-4">

        {reports.length === 0 && selectedProject && (
          <p className="text-gray-400">No reports found</p>
        )}

        {reports.map((r) => (
          <div
            key={r.id}
            className="p-4 bg-[#111827] rounded flex justify-between"
          >
            <div>
              <p>Report ID: {r.id}</p>
              <p className="text-xs text-gray-400">
                {new Date(r.created_at).toLocaleString()}
              </p>
            </div>

            <div className="flex gap-2">
              <button
                onClick={() =>
                  router.push(`/dashboard/report/${r.id}`)
                }
                className="px-3 py-1 bg-indigo-600 rounded"
              >
                View
              </button>

              <button
                onClick={() => deleteReport(r.id)}
                className="px-3 py-1 bg-red-600 rounded"
              >
                Delete
              </button>
            </div>
          </div>
        ))}

      </div>

    </div>
  );
}