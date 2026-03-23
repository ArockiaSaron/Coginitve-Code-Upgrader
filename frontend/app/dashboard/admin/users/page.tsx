"use client";

import { useEffect, useState } from "react";
import api from "@/lib/api";

export default function UsersPage() {
  const [users, setUsers] = useState<any[]>([]);

  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchUsers();
  }, []);

  // ================= FETCH USERS =================
  const fetchUsers = async () => {
    try {
      const res = await api.get("/admin/users");
      setUsers(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  // ================= EMAIL VALIDATION =================
  const isValidEmail = (email: string) =>
    /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);

  // ================= CREATE ADMIN =================
  const createAdmin = async () => {
    if (!name || !email || !password) {
      alert("⚠️ All fields are required");
      return;
    }

    if (!isValidEmail(email)) {
      alert("❌ Invalid email format");
      return;
    }

    try {
      setLoading(true);

      await api.post("/admin/create-admin", {
        name,
        email,
        password,
      });

      alert("✅ Admin created successfully");

      setName("");
      setEmail("");
      setPassword("");

      fetchUsers();
    } catch (err: any) {
      console.error(err);

      const msg = err.response?.data?.detail;

      if (msg === "User exists") {
        alert("⚠️ This email is already registered");
      } else {
        alert(msg || "❌ Failed to create admin");
      }
    } finally {
      setLoading(false);
    }
  };

  // ================= DELETE ADMIN =================
  const deleteAdmin = async (id: string) => {
    if (!confirm("⚠️ Delete this admin?")) return;

    try {
      await api.delete(`/admin/delete-admin/${id}`);
      fetchUsers();
    } catch (err) {
      console.error(err);
      alert("Failed to delete admin");
    }
  };

  // ================= DISABLE USER =================
  const disableUser = async (id: string) => {
    try {
      await api.post(`/admin/disable-user/${id}`);
      fetchUsers();
    } catch (err) {
      console.error(err);
    }
  };

  // ================= ENABLE USER =================
  const enableUser = async (id: string) => {
    try {
      await api.post(`/admin/enable-user/${id}`);
      fetchUsers();
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div>
      <h1 className="text-2xl mb-6 font-bold">Users Management</h1>

      {/* ================= CREATE ADMIN CARD ================= */}
      <div className="mb-8 p-6 rounded-xl bg-white/5 backdrop-blur-lg border border-white/10 shadow-lg">
        <h2 className="mb-4 font-semibold text-lg">Create Admin</h2>

        <div className="grid md:grid-cols-3 gap-4">
          <input
            placeholder="Name"
            className="p-3 rounded-md bg-black border border-gray-700"
            value={name}
            onChange={(e) => setName(e.target.value)}
          />

          <input
            placeholder="Email"
            className="p-3 rounded-md bg-black border border-gray-700"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
          />

          <input
            type="password"
            placeholder="Password"
            className="p-3 rounded-md bg-black border border-gray-700"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
          />
        </div>

        <button
          onClick={createAdmin}
          disabled={loading}
          className="mt-4 px-5 py-2 bg-indigo-600 rounded-md hover:bg-indigo-700 transition"
        >
          {loading ? "Creating..." : "Create Admin"}
        </button>
      </div>

      {/* ================= USERS LIST ================= */}
      <div className="space-y-4">
        {users.map((u) => (
          <div
            key={u.id}
            className="flex justify-between items-center bg-[#111827] p-4 rounded-lg"
          >
            <div>
              <p className="font-semibold">{u.name}</p>
              <p className="text-sm text-gray-400">{u.email}</p>
              <p className="text-xs text-gray-500">
                Role: {u.role} {u.primary_admin && "(Primary)"}
              </p>
            </div>

            <div className="flex gap-2">
              {u.role === "user" && (
                <button
                  onClick={() => disableUser(u.id)}
                  className="px-3 py-1 bg-yellow-600 rounded"
                >
                  Disable
                </button>
              )}

              {u.role === "disabled" && (
                <button
                  onClick={() => enableUser(u.id)}
                  className="px-3 py-1 bg-green-600 rounded"
                >
                  Enable
                </button>
              )}

              {u.role === "admin" && !u.primary_admin && (
                <button
                  onClick={() => deleteAdmin(u.id)}
                  className="px-3 py-1 bg-red-600 rounded"
                >
                  Delete
                </button>
              )}
            </div>
          </div>
        ))}

        {users.length === 0 && (
          <p className="text-gray-400">No users found</p>
        )}
      </div>
    </div>
  );
}