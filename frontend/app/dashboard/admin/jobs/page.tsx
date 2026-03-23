"use client";

import { useEffect, useState } from "react";
import api from "@/lib/api";

export default function JobsPage() {
  const [jobs, setJobs] = useState<any[]>([]);

  useEffect(() => {
    fetchJobs();
  }, []);

  const fetchJobs = async () => {
    const res = await api.get("/admin/jobs");
    setJobs(res.data);
  };

  return (
    <div>

      <h1 className="text-2xl mb-6 font-bold">Jobs</h1>

      {jobs.map((j) => (
        <div
          key={j.id}
          className="bg-[#111827] p-4 rounded mb-3"
        >
          <p>Type: {j.type}</p>
          <p>Status: {j.status}</p>
          <p className="text-sm text-gray-400">
            Project: {j.project_id}
          </p>
        </div>
      ))}

    </div>
  );
}