"use client";

import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import api from "@/lib/api";
import { useAuthStore } from "@/store/authStore";

export default function ProgressPage() {
  const params = useParams();
  const job_id = params?.job_id as string;

  const router = useRouter();
  const user = useAuthStore((state) => state.user);

  const [progress, setProgress] = useState(0);
  const [status, setStatus] = useState("starting");

  useEffect(() => {
    if (!user) {
      router.replace("/login");
    }
  }, [user]);

  useEffect(() => {
    if (!job_id) return;

    let isMounted = true;

    const interval = setInterval(async () => {
      try {
        const res = await api.get(`/jobs/${job_id}/progress`);

        if (!isMounted) return;

        setProgress(res.data.progress);
        setStatus(res.data.status);

        if (res.data.status === "completed") {
          clearInterval(interval);

          try {
            const jobRes = await api.get(`/jobs/${job_id}`);

            const refId = jobRes.data.reference_id;
            const type = jobRes.data.type;

            setTimeout(() => {

              if (type === "analysis") {
                router.replace(`/dashboard/results/${refId}`);
              }

              else if (type === "upgrade") {
                router.replace(`/dashboard/upgrade/result/${refId}`);
              }

              // ✅🔥 FIX ADDED HERE
              else if (type === "report") {
                router.replace(`/dashboard/report/${refId}`);
              }

            }, 1000);

          } catch (err) {
            console.error("Job fetch error:", err);
          }
        }

        if (res.data.status === "failed") {
          clearInterval(interval);
          setStatus("failed");
        }

      } catch (err) {
        console.error("Progress error:", err);
      }
    }, 2000);

    return () => {
      isMounted = false;
      clearInterval(interval);
    };
  }, [job_id]);

  if (!user) return null;

  return (
    <div className="min-h-screen flex flex-col items-center justify-center bg-[#0B0F19] text-white">

      <h1 className="text-3xl font-bold mb-8">
        Processing...
      </h1>

      <div className="w-full max-w-md h-4 bg-gray-800 rounded-full overflow-hidden mb-4">
        <div
          className="h-full bg-gradient-to-r from-indigo-500 to-purple-600 transition-all duration-500"
          style={{ width: `${progress}%` }}
        />
      </div>

      <p className="text-gray-400 mb-2">{progress}% completed</p>
      <p className="text-gray-500">Status: {status}</p>

      {status === "completed" && (
        <p className="text-green-400 mt-4">
          Preparing results...
        </p>
      )}

      {status === "failed" && (
        <p className="text-red-400 mt-4">
          Job failed. Please retry.
        </p>
      )}
    </div>
  );
}