"use client";

import { useEffect, useState } from "react";
import api from "@/lib/api";
import { useRouter } from "next/navigation";

export default function AnalysesPage() {
  const router = useRouter();

  const [projects, setProjects] = useState<any[]>([]);
  const [selectedProject, setSelectedProject] = useState<string>("");

  const [analyses, setAnalyses] = useState<any[]>([]);
  const [compareIds, setCompareIds] = useState<string[]>([]);
  const [compareResult, setCompareResult] = useState<any>(null);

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
  // DELETE ANALYSIS
  // =========================
  const deleteAnalysis = async (id: string) => {
    if (!confirm("Delete this analysis?")) return;

    try {
      await api.delete(`/analysis/${id}`);
      fetchAnalyses(selectedProject);
    } catch (err) {
      console.error(err);
    }
  };

  // =========================
  // SELECT FOR COMPARE
  // =========================
  const toggleCompare = (id: string) => {
    let updated = [...compareIds];

    if (updated.includes(id)) {
      updated = updated.filter((i) => i !== id);
    } else {
      if (updated.length < 2) {
        updated.push(id);
      }
    }

    setCompareIds(updated);
  };

  // =========================
  // COMPARE ANALYSES
  // =========================
  const runCompare = async () => {
    if (compareIds.length !== 2) {
      alert("Select exactly 2 analyses");
      return;
    }

    try {
      const res = await api.post(
        `/analysis/compare/${compareIds[0]}/${compareIds[1]}`
      );
      setCompareResult(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div className="p-8 text-white bg-[#0B0F19] min-h-screen">

      {/* HEADER */}
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold">Analyses</h1>

        <button
          onClick={() => router.push("/dashboard")}
          className="px-4 py-2 border border-gray-700 rounded"
        >
          ← Back to Dashboard
        </button>
      </div>

      {/* PROJECT SELECT */}
      <div className="mb-6">
        <select
          value={selectedProject}
          onChange={(e) => {
            setSelectedProject(e.target.value);
            fetchAnalyses(e.target.value);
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

      {/* ANALYSIS LIST */}
      <div className="space-y-4">

        {analyses.length === 0 && selectedProject && (
          <p className="text-gray-400">No analyses found</p>
        )}

        {analyses.map((a) => (
          <div
            key={a.id}
            className="p-4 bg-[#111827] rounded flex justify-between items-center"
          >
            {/* LEFT */}
            <div>
              <p>ID: {a.id}</p>
              <p className="text-sm text-gray-400">
                Risk: {a.risk_score} | Debt: {a.tech_debt_score}
              </p>
              <p className="text-xs text-gray-500">
                {new Date(a.created_at).toLocaleString()}
              </p>
            </div>

            {/* RIGHT */}
            <div className="flex gap-2">

              <button
                onClick={() =>
                  router.push(`/dashboard/results/${a.id}`)
                }
                className="px-3 py-1 bg-indigo-600 rounded"
              >
                View
              </button>

              <button
                onClick={() => toggleCompare(a.id)}
                className={`px-3 py-1 rounded ${
                  compareIds.includes(a.id)
                    ? "bg-green-600"
                    : "bg-gray-600"
                }`}
              >
                Compare
              </button>

              <button
                onClick={() => deleteAnalysis(a.id)}
                className="px-3 py-1 bg-red-600 rounded"
              >
                Delete
              </button>

            </div>
          </div>
        ))}

      </div>

      {/* COMPARE BUTTON */}
      {compareIds.length > 0 && (
        <div className="mt-6">
          <button
            onClick={runCompare}
            className="px-4 py-2 bg-yellow-600 rounded"
          >
            Run Compare
          </button>
        </div>
      )}

      {/* COMPARE RESULT */}
      {compareResult && (
        <div className="mt-6 bg-[#111827] p-6 rounded-lg">
          <h2 className="text-lg mb-4">Comparison Result</h2>

          <p>Risk Change: {compareResult.risk_change}</p>
          <p>Tech Debt Change: {compareResult.tech_debt_change}</p>
          <p>Complexity Change: {compareResult.complexity_change}</p>
        </div>
      )}

    </div>
  );
}