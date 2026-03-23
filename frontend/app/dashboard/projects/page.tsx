"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import api from "@/lib/api";

export default function ProjectPage() {
  const router = useRouter();

  const [projects, setProjects] = useState<any[]>([]);
  const [editingId, setEditingId] = useState<string | null>(null);
  const [newName, setNewName] = useState("");

  useEffect(() => {
    fetchProjects();
  }, []);

  // =========================
  // FETCH PROJECTS
  // =========================
  const fetchProjects = async () => {
    try {
      const res = await api.get("/projects/");
      setProjects(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  // =========================
  // DELETE PROJECT
  // =========================
  const deleteProject = async (id: string) => {
    if (!confirm("Delete this project?")) return;

    try {
      await api.delete(`/projects/${id}`);
      fetchProjects();
    } catch (err) {
      console.error(err);
    }
  };

  // =========================
  // START RENAME
  // =========================
  const startRename = (project: any) => {
    setEditingId(project.id);
    setNewName(project.name);
  };

  // =========================
  // SAVE RENAME
  // =========================
  const saveRename = async (id: string) => {
    try {
      await api.patch(`/projects/${id}?name=${newName}`);
      setEditingId(null);
      fetchProjects();
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div className="p-8 text-white bg-[#0B0F19] min-h-screen">

      {/* HEADER */}
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold">Projects</h1>

        <button
          onClick={() => router.push("/dashboard")}
          className="px-4 py-2 border border-gray-700 rounded"
        >
          ← Back to Dashboard
        </button>
      </div>

      {/* PROJECT LIST */}
      <div className="space-y-4">

        {projects.length === 0 && (
          <p className="text-gray-400">No projects found</p>
        )}

        {projects.map((p) => (
          <div
            key={p.id}
            className="p-4 bg-[#111827] rounded flex justify-between items-center"
          >
            {/* LEFT SIDE */}
            <div className="flex-1">

              {editingId === p.id ? (
                <div className="flex gap-2">
                  <input
                    value={newName}
                    onChange={(e) => setNewName(e.target.value)}
                    className="px-3 py-2 bg-black border border-gray-700 rounded w-full"
                  />

                  <button
                    onClick={() => saveRename(p.id)}
                    className="px-3 py-1 bg-indigo-600 rounded"
                  >
                    Save
                  </button>

                  <button
                    onClick={() => setEditingId(null)}
                    className="px-3 py-1 bg-gray-600 rounded"
                  >
                    Cancel
                  </button>
                </div>
              ) : (
                <div>
                  <p className="text-lg">{p.name}</p>
                  <p className="text-xs text-gray-400">{p.id}</p>
                </div>
              )}

            </div>

            {/* RIGHT SIDE */}
            <div className="flex gap-2">

              <button
                onClick={() => startRename(p)}
                className="px-3 py-1 bg-yellow-600 rounded"
              >
                Rename
              </button>

              <button
                onClick={() => deleteProject(p.id)}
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