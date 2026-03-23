"use client";

import { useRouter, usePathname } from "next/navigation";
import { useAuthStore } from "@/store/authStore";
import Logo from "@/components/common/Logo";
import { useState } from "react";
import api from "@/lib/api";

export default function Navbar() {
  const router = useRouter();
  const pathname = usePathname();

  const user = useAuthStore((state) => state.user);
  const logout = useAuthStore((state) => state.logout);

  const [open, setOpen] = useState(false);

  const isDashboard = pathname.startsWith("/dashboard");

  const deleteAccount = async () => {
    const confirmDelete = window.confirm(
      "⚠️ Delete your account permanently?\nThis cannot be undone."
    );

    if (!confirmDelete) return;

    try {
      await api.delete("/auth/delete-account");
      logout();
      router.replace("/");
    } catch (err) {
      console.error(err);
      alert("Failed to delete account");
    }
  };

  return (
    <nav className="flex justify-between px-8 py-6 border-b border-gray-800 relative z-50">

      {/* LEFT */}
      <div className="flex items-center gap-6">
        <Logo size={36} />

        {isDashboard && user && (
        <div className="flex gap-4 text-gray-300 text-sm">
          <button onClick={() => router.push("/dashboard")}>Dashboard</button>
          <button onClick={() => router.push("/dashboard/projects")}>Projects</button>
          <button onClick={() => router.push("/dashboard/analyses")}>Analyses</button>
          <button onClick={() => router.push("/dashboard/upgrades")}>Upgrades</button>
          <button onClick={() => router.push("/dashboard/reports")}>Reports</button>

          {/* ✅ ADMIN ONLY */}
          {user.role === "admin" && (
            <button
              onClick={() => router.push("/dashboard/admin")}
              className="text-yellow-400"
            >
              Admin
            </button>
          )}
        </div>
      )}
      </div>

      {/* RIGHT */}
      <div className="flex gap-4 items-center">

        {isDashboard && user ? (
          <>
            {/* Username */}
            <button
              onClick={() => setOpen(!open)}
              className="text-gray-300 hover:text-white"
            >
              {user.name}
            </button>

            {/* Logout */}
            <button
              onClick={() => {
                logout();
                router.replace("/");
              }}
              className="px-4 py-2 bg-red-600 rounded-md hover:bg-red-700 transition shadow-md"
            >
              Logout
            </button>
          </>
        ) : (
          <>
            {/* LOGIN */}
            <button
              onClick={() => router.push("/login")}
              className="px-4 py-2 rounded-md border border-gray-600 text-gray-300 hover:text-white hover:border-gray-400 transition"
            >
              Login
            </button>

            {/* SIGNUP */}
            <button
              onClick={() => router.push("/signup")}
              className="px-4 py-2 bg-gradient-to-r from-indigo-500 to-purple-600 rounded-md text-white hover:opacity-90 transition shadow-md"
            >
              Signup
            </button>
          </>
        )}

      </div>

      {/* PROFILE DROPDOWN */}
      {open && user && (
        <div className="absolute right-8 top-20 w-80 bg-[#111827] border border-gray-700 rounded-xl p-6 shadow-xl z-50">

          <h2 className="text-lg mb-4 font-semibold">Profile</h2>

          <p className="text-gray-400">Name</p>
          <p>{user.name}</p>

          <p className="text-gray-400 mt-3">Email</p>
          <p>{user.email || "Not available"}</p>

          <button
            onClick={deleteAccount}
            className="mt-6 w-full py-2 bg-red-600 rounded-md hover:bg-red-700"
          >
            Delete Account
          </button>

        </div>
      )}

    </nav>
  );
}