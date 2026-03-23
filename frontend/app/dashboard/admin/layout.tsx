"use client";

import { useRouter, usePathname } from "next/navigation";

export default function AdminLayout({ children }: any) {
  const router = useRouter();
  const pathname = usePathname();

  const navItem = (path: string, label: string) => {
    const active = pathname === path;

    return (
      <button
        onClick={() => router.push(path)}
        className={`text-left px-3 py-2 rounded-md transition ${
          active
            ? "bg-indigo-600 text-white"
            : "text-gray-400 hover:bg-gray-800 hover:text-white"
        }`}
      >
        {label}
      </button>
    );
  };

  return (
    <div className="flex min-h-screen bg-[#0B0F19] text-white">

      {/* SIDEBAR */}
      <div className="w-64 bg-[#111827] p-6 border-r border-gray-800">

        <h2 className="text-xl font-bold mb-6">Admin Panel</h2>

        <nav className="flex flex-col gap-2">

          {navItem("/dashboard/admin", "Overview")}
          {navItem("/dashboard/admin/users", "Users")}
          {navItem("/dashboard/admin/projects", "Projects")}
          {navItem("/dashboard/admin/jobs", "Jobs")}

        </nav>
      </div>

      {/* CONTENT */}
      <div className="flex-1 p-6">

        {/* 🔥 TOP BAR */}
        <div className="flex justify-between items-center mb-6">

          <h1 className="text-2xl font-bold">System Overview</h1>

          <button
            onClick={() => router.push("/dashboard")}
            className="px-4 py-2 border border-gray-700 rounded-md hover:bg-gray-800"
          >
            ← Back to Dashboard
          </button>

        </div>

        {children}

      </div>

    </div>
  );
}