"use client";

import { useEffect, useState } from "react";
import { useProjectStore } from "@/store/projectStore";
import api from "@/lib/api";

export default function ProjectSelector({
  className = "",
}: {
  className?: string;
}) {
  const [projects, setProjects] = useState<any[]>([]);
  const projectId = useProjectStore((state) => state.projectId);
  const setProject = useProjectStore((state) => state.setProject);

  useEffect(() => {
    fetchProjects();
  }, []);

  const fetchProjects = async () => {
    try {
      const res = await api.get("/projects");
      setProjects(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <select
      value={projectId || ""}
      onChange={(e) => setProject(e.target.value)}
      className={`h-10 px-3 rounded-md bg-[#111827] border border-gray-700 text-white ${className}`}
    >
      <option value="">Select Project</option>

      {projects.map((p) => (
        <option key={p.id} value={p.id}>
          {p.name}
        </option>
      ))}
    </select>
  );
}