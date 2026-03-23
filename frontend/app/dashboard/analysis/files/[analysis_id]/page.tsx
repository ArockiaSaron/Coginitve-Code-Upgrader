"use client";

import { useParams, useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import api from "@/lib/api";

export default function FilesPage() {
  const { analysis_id } = useParams();
  const router = useRouter();

  const [files, setFiles] = useState<any>({});

  useEffect(() => {
    fetchFiles();
  }, []);

  const fetchFiles = async () => {
    const res = await api.get(`/analysis/${analysis_id}/files`);
    setFiles(res.data);
  };

  return (
    <div className="p-8 text-white">

      <button
        onClick={() => router.back()}
        className="mb-6 px-4 py-2 border border-gray-700"
      >
        ← Back
      </button>

      <h1 className="text-2xl mb-6">Project Files</h1>

      {Object.entries(files).map(([category, items]: any) => (
        <div key={category} className="mb-6">

          <h2 className="text-indigo-400 mb-2 capitalize">
            {category}
          </h2>

          <div className="space-y-2">
            {items.map((f: any, i: number) => (
              <div
                key={i}
                className="bg-black px-4 py-2 rounded border border-gray-700"
              >
                {f.path}
              </div>
            ))}
          </div>

        </div>
      ))}

    </div>
  );
}