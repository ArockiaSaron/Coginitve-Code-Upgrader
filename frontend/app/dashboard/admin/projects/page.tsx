"use client";

import { useEffect, useState } from "react";
import api from "@/lib/api";

export default function ProjectsPage() {
  const [projects, setProjects] = useState<any[]>([]);

  useEffect(() => {
    fetchProjects();
  }, []);

  const fetchProjects = async () => {
    const res = await api.get("/admin/projects");
    setProjects(res.data);
  };

  const deleteProject = async (id: string) => {
    if (!confirm("Delete project?")) return;

    await api.delete(`/admin/project/${id}`);
    fetchProjects();
  };

  return (
    <div>

      <h1 className="text-2xl mb-6 font-bold">Projects</h1>

      {projects.map((p) => (
        <div
          key={p.id}
          className="flex justify-between bg-[#111827] p-4 rounded mb-3"
        >
          <div>{p.name}</div>

          <button
            onClick={() => deleteProject(p.id)}
            className="bg-red-600 px-3 py-1 rounded"
          >
            Delete
          </button>
        </div>
      ))}

    </div>
  );
}