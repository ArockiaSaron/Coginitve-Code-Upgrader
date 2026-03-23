"use client";

import { useAuthStore } from "@/store/authStore";
import { useProjectStore } from "@/store/projectStore";
import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";

import DashboardLayout from "@/components/layout/DashboardLayout";
import StatsCard from "@/components/dashboard/StatsCard";
import DashboardChart from "@/components/dashboard/DashboardChart";
import ProjectSelector from "@/components/dashboard/ProjectSelector";

import { getDashboardData } from "@/services/dashboardService";
import { getProjectMetrics } from "@/services/projectService";

export default function Dashboard() {
  const user = useAuthStore((state) => state.user);
  const projectId = useProjectStore((state) => state.projectId);
  const clearProject = useProjectStore((state) => state.clearProject);

  const router = useRouter();

  const [globalData, setGlobalData] = useState<any>(null);
  const [projectData, setProjectData] = useState<any>(null);
  const [chartData, setChartData] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    clearProject();
  }, []);

  useEffect(() => {
    if (!user) router.replace("/login");
    else fetchGlobal();
  }, [user]);

  useEffect(() => {
    if (projectId) fetchProjectMetrics();
  }, [projectId]);

  const fetchGlobal = async () => {
    setLoading(true);
    const res = await getDashboardData();
    setGlobalData(res);
    setLoading(false);
  };

  const fetchProjectMetrics = async () => {
    const res = await getProjectMetrics(projectId as string);
    setProjectData(res);

    const formatted = res.timestamps.map((time: string, i: number) => ({
      date: new Date(time).toLocaleDateString(),
      risk: res.risk_series[i],
      debt: res.debt_series[i],
    }));

    setChartData(formatted);
  };

  if (!user) return null;

  return (
    <DashboardLayout>

      <h1 className="text-3xl font-bold mb-6">Dashboard</h1>

      {/* 🔥 SELECT + NEW PROJECT */}
      <div className="flex items-center gap-4 mb-6">

  <ProjectSelector />

  <button
    onClick={() => router.push("/dashboard/upload")}
    className="h-10 px-4 bg-indigo-600 rounded-md hover:bg-indigo-700 flex items-center"
  >
    + New Project
  </button>

</div>

      {/* GLOBAL */}
      {loading ? (
        <p className="text-gray-400 mb-8">Loading...</p>
      ) : (
        <div className="grid md:grid-cols-3 gap-6 mb-8">
          <StatsCard title="Projects" value={globalData?.projects ?? 0} />
          <StatsCard title="Analyses" value={globalData?.analyses ?? 0} />
          <StatsCard title="Upgrades" value={globalData?.upgrades ?? 0} />
        </div>
      )}

      {!projectId && (
        <div className="glass-card p-8 text-center">
          <p className="text-gray-400">No project selected</p>
        </div>
      )}

      {projectId && (
        <>
          <div className="grid md:grid-cols-3 gap-6 mb-8">
            <StatsCard title="Total Analyses" value={projectData?.analysis_count ?? 0} />
            <StatsCard title="Latest Risk" value={projectData?.risk_series?.slice(-1)[0] ?? 0} />
            <StatsCard title="Latest Debt" value={projectData?.debt_series?.slice(-1)[0] ?? 0} />
          </div>

          <div className="glass-card p-6">
            <DashboardChart data={chartData} />
          </div>
        </>
      )}

    </DashboardLayout>
  );
}