"use client";

import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import api from "@/lib/api";
import SideBySideDiff from "@/components/dashboard/SideBySideDiff";
import DiffViewer from "@/components/dashboard/DiffViewer";

export default function UpgradeResultPage() {
  const { run_id } = useParams();
  const router = useRouter();

  const [summary, setSummary] = useState<any>(null);
  const [files, setFiles] = useState<any[]>([]);
  const [selectedFile, setSelectedFile] = useState<any>(null);

  const [viewMode, setViewMode] = useState<"side" | "inline">("side");

  // ✅ STORE run_id + fetch data
  useEffect(() => {
  if (run_id) {
    // 🔥 FORCE SAVE (IMPORTANT)
    localStorage.setItem("run_id", run_id.toString());

    fetchData();
  }
}, [run_id]);

  const fetchData = async () => {
    try {
      const res1 = await api.get(`/upgrade/runs/${run_id}`);
      const res2 = await api.get(`/upgrade/runs/${run_id}/files`);

      setSummary(res1.data);
      setFiles(res2.data);
      setSelectedFile(res2.data[0]);
    } catch (err) {
      console.error("Upgrade fetch error:", err);
    }
  };

  // ✅ DOWNLOAD ZIP
  const handleDownload = () => {
    window.open(
      `http://localhost:8000/export/download-upgraded-code/${run_id}`,
      "_blank"
    );
  };

  // ✅ GENERATE REPORT (FINAL FIXED)
  const handleGenerateReport = async () => {
    try {
      const analysis_id =
        summary?.analysis_id || localStorage.getItem("analysis_id");

      if (!analysis_id) {
        alert("Analysis ID missing");
        return;
      }

      // get project_id from backend
      const analysisRes = await api.get(`/analysis/${analysis_id}`);
      const project_id = analysisRes.data?.project_id;

      if (!project_id) {
        alert("Project ID not found");
        return;
      }

      const res = await api.post(
        `/reports/generate?project_id=${project_id}&analysis_id=${analysis_id}&run_id=${run_id}`
      );

      const jobId = res.data.job_id;

      router.push(`/dashboard/progress/${jobId}`);
    } catch (err: any) {
      console.error(err);

      const msg =
        err?.response?.data?.detail ||
        JSON.stringify(err?.response?.data) ||
        "Report generation failed";

      alert(msg);
    }
  };

  return (
    <div className="min-h-screen bg-[#0B0F19] text-white flex flex-col">

      {/* HEADER */}
      <div className="p-4 border-b border-gray-800 flex justify-between items-center">

        <button
          onClick={() => router.push("/dashboard/upgrades")}
          className="px-4 py-2 border border-gray-700 rounded-md hover:bg-gray-800"
        >
          ← Back
        </button>

        <div className="flex items-center gap-3">

          {/* TOGGLE */}
          <div className="flex gap-2">
            <button
              onClick={() => setViewMode("side")}
              className={`px-3 py-1 rounded ${
                viewMode === "side" ? "bg-indigo-600" : "bg-gray-700"
              }`}
            >
              Side
            </button>

            <button
              onClick={() => setViewMode("inline")}
              className={`px-3 py-1 rounded ${
                viewMode === "inline" ? "bg-indigo-600" : "bg-gray-700"
              }`}
            >
              Inline
            </button>
          </div>

          {/* DOWNLOAD CODE */}
          <button
            onClick={handleDownload}
            className="px-4 py-2 bg-green-600 rounded-md hover:bg-green-700"
          >
            ⬇ Download Code
          </button>

          {/* GENERATE REPORT */}
          <button
            onClick={handleGenerateReport}
            className="px-4 py-2 bg-indigo-600 rounded-md hover:bg-indigo-700"
          >
            📄 Generate Report
          </button>

        </div>
      </div>

      <div className="flex flex-1 overflow-hidden">

        {/* SIDEBAR */}
        <div className="w-64 bg-[#111827] p-4 border-r border-gray-800 overflow-y-auto">
          <h2 className="font-semibold mb-4 text-gray-300">Files</h2>

          {files.map((file) => (
            <button
              key={file.id}
              onClick={() => setSelectedFile(file)}
              className={`block w-full text-left px-3 py-2 rounded-md text-sm ${
                selectedFile?.id === file.id
                  ? "bg-indigo-600"
                  : "hover:bg-gray-800"
              }`}
            >
              📄 {file.original_path}
            </button>
          ))}
        </div>

        {/* CONTENT */}
        <div className="flex-1 p-6 overflow-auto">

          {/* SUMMARY */}
          {summary && (
            <div className="mb-6 p-4 bg-[#111827] rounded-lg border border-gray-700">
              <h1 className="text-2xl font-bold mb-2">
                Upgrade Summary
              </h1>
              <p className="text-gray-300">
                {summary?.summary?.text}
              </p>
            </div>
          )}

          {/* FILE VIEW */}
          {selectedFile && (
            <>
              <div className="flex justify-between mb-4">
                <h2>📄 {selectedFile.original_path}</h2>
                <span className="text-gray-400">
                  Confidence: {selectedFile.summary?.confidence}
                </span>
              </div>

              {viewMode === "side" ? (
                <SideBySideDiff diff={selectedFile.diff} />
              ) : (
                <DiffViewer diff={selectedFile.diff} />
              )}
            </>
          )}

        </div>
      </div>
    </div>
  );
}