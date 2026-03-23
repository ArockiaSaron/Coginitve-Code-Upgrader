"use client";

import { useState, useEffect } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import api from "@/lib/api";
import Logo from "@/components/common/Logo";

export default function ResetPassword() {
  const router = useRouter();
  const searchParams = useSearchParams();

  const tokenFromUrl = searchParams.get("token");

  const [token, setToken] = useState("");
  const [password, setPassword] = useState("");
  const [message, setMessage] = useState("");

  // Protect route + set token
  useEffect(() => {
    if (!tokenFromUrl) {
      router.replace("/forgot-password"); // block direct access
    } else {
      setToken(tokenFromUrl); // ✅ set token
    }
  }, [tokenFromUrl]);

  const handleReset = async () => {
    // Prevent empty password
    if (!password) {
      setMessage("Password is required");
      return;
    }

    try {
      setMessage("");

      await api.post(
        `/auth/reset-password?token=${token}&new_password=${password}`
      );

      // Success message
      setMessage("Password updated successfully! Redirecting...");

      setTimeout(() => {
        router.replace("/login");
      }, 1500);

    } catch (err: any) {
      const detail = err.response?.data?.detail;

      let errorMessage = "Error";

      // Handle FastAPI validation
      if (Array.isArray(detail)) {
        errorMessage = detail.map((e: any) => e.msg).join(", ");
      } else if (typeof detail === "string") {
        errorMessage = detail;
      }

      setMessage(errorMessage);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-[#0B0F19] text-white">
      <div className="w-full max-w-md p-8 bg-[#111827] rounded-xl border border-gray-800">
        <div className="flex justify-center mb-6">
          <Logo size={50} />
        </div>
        <h2 className="text-2xl font-bold mb-6 text-center">
          Reset Password
        </h2>

        {/* Message */}
        {message && (
          <div className="mb-4 p-3 rounded-lg bg-gray-800 text-sm text-center">
            {message}
          </div>
        )}

        {/* Password Input */}
        <div className="relative mb-4">
          <input
            type="password"
            placeholder="New Password"
            className="w-full p-3 rounded-lg bg-black border border-gray-700"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
          />
        </div>

        {/* Submit */}
        <button
          onClick={handleReset}
          className="w-full py-3 bg-indigo-600 rounded-lg hover:bg-indigo-700 transition"
        >
          Reset Password
        </button>

        {/* Back */}
        <button
          onClick={() => router.push("/login")}
          className="w-full mt-4 py-2 border border-gray-700 rounded-lg hover:bg-gray-800 transition"
        >
          Back to Login
        </button>

      </div>
    </div>
  );
}