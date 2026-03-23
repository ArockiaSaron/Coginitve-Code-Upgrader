"use client";

import { useState, useEffect, useRef } from "react";
import { useRouter } from "next/navigation";
import { uploadProject } from "@/services/projectUploadService";
import { useProjectStore } from "@/store/projectStore";
import { useAuthStore } from "@/store/authStore";

export default function UploadPage() {
  const router = useRouter();

  const [projectName, setProjectName] = useState("");
  const [file, setFile] = useState<File | null>(null);
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  const fileInputRef = useRef<HTMLInputElement | null>(null);

  const user = useAuthStore((state) => state.user);
  const setProjectId = useProjectStore((state) => state.setProjectId);

  // 🔒 Protect route
  useEffect(() => {
    if (!user) {
      router.replace("/login");
    }
  }, [user]);

  if (!user) return null;

  // Drag drop
  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();

    if (loading) return;

    const droppedFile = e.dataTransfer.files[0];

    if (!droppedFile) return;

    if (!droppedFile.name.endsWith(".zip")) {
      setMessage("Only ZIP files allowed");
      return;
    }

    setFile(droppedFile);
    setMessage("");
  };

  // File picker
  const handleFileSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (loading) return;

    const selected = e.target.files?.[0];

    if (!selected) return;

    if (!selected.name.endsWith(".zip")) {
      setMessage("Only ZIP files allowed");
      return;
    }

    setFile(selected);
    setMessage("");
  };

  // Remove file
  const handleRemoveFile = () => {
    if (loading) return;

    setFile(null);

    if (fileInputRef.current) {
      fileInputRef.current.value = "";
    }
  };

  // Upload
  const handleUpload = async () => {
    if (!projectName.trim()) {
      setMessage("Project name is required");
      return;
    }

    if (!file) {
      setMessage("Please upload a ZIP file");
      return;
    }

    try {
      setLoading(true);
      setMessage("");

      const res = await uploadProject(projectName, file);

      if (res.status === "analysis_already_running") {
        setMessage("⚠️ Analysis already running for this project");
        return;
      }

      // ✅ Save project globally
      setProjectId(res.project_id);

      // ✅ Reset UI
      setProjectName("");
      setFile(null); 

      if (fileInputRef.current) {
        fileInputRef.current.value = "";
      }

      // 🚀 Redirect to progress page
      router.push(`/dashboard/progress/${res.job_id}`);

    } catch (err: any) {
      console.error(err);
      setMessage(err?.response?.data?.detail || "Upload failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-[#0B0F19] text-white p-8">

      {/* Back Button */}
      <button
        onClick={() => router.push("/dashboard")}
        className="mb-6 px-4 py-2 border border-gray-700 rounded-md hover:bg-gray-800"
      >
        ← Back to Dashboard
      </button>

      <h1 className="text-3xl font-bold mb-8">Upload Project</h1>

      {/* Project Name */}
      <input
        type="text"
        placeholder="Project Name"
        className="w-full max-w-md p-3 mb-6 rounded-lg bg-black border border-gray-700"
        value={projectName}
        onChange={(e) => setProjectName(e.target.value)}
        disabled={loading}
      />

      {/* Drag & Drop */}
      <div
        onDrop={handleDrop}
        onDragOver={(e) => e.preventDefault()}
        className="w-full max-w-md h-40 border-2 border-dashed border-gray-600 flex flex-col items-center justify-center rounded-lg mb-4 cursor-pointer hover:border-indigo-500 transition"
      >
        <p className="mb-2">Drag & Drop ZIP file</p>

        <label className="text-indigo-400 cursor-pointer">
          or click to browse
          <input
            type="file"
            accept=".zip"
            multiple={false}
            ref={fileInputRef}
            className="hidden"
            onChange={handleFileSelect}
          />
        </label>
      </div>

      {/* Selected File */}
      {file && (
        <div className="flex items-center justify-between w-full max-w-md mb-4 p-3 bg-gray-800 rounded-lg">
          <span className="text-sm truncate">{file.name}</span>

          <button
            onClick={handleRemoveFile}
            className="text-red-400 hover:text-red-600 text-sm"
          >
            Remove
          </button>
        </div>
      )}

      {/* Upload Button */}
      <button
        onClick={handleUpload}
        disabled={loading}
        className="px-6 py-3 bg-indigo-600 rounded-lg hover:bg-indigo-700 transition disabled:opacity-50"
      >
        {loading ? "Uploading..." : "Upload & Analyze"}
      </button>

      {/* Message */}
      {message && (
        <div className="mt-6 text-sm text-gray-300">
          {message}
        </div>
      )}

    </div>
  );
}