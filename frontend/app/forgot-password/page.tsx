"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import api from "@/lib/api";
import Logo from "@/components/common/Logo";

export default function ForgotPassword() {
  const [email, setEmail] = useState("");
  const [message, setMessage] = useState("");
  const router = useRouter();

  const handleSubmit = async () => {
  if (!email) {
    setMessage("Email is required");
    return;
  }

  try {
    setMessage("");

    const res = await api.post(
      `/auth/forgot-password?email=${email}`
    );

    const token = res.data.reset_token;

    router.push(`/reset-password?token=${token}`);

  } catch (err: any) {
    const detail = err.response?.data?.detail;

    let errorMessage = "Error";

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
          Forgot Password
        </h2>

        {message && (
          <div className="mb-4 p-3 bg-gray-800 rounded text-sm">
            {message}
          </div>
        )}

        <input
          type="email"
          placeholder="Enter your email"
          className="w-full p-3 mb-4 bg-black border border-gray-700 rounded-lg"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
        />

        <button
          onClick={handleSubmit}
          className="w-full py-3 bg-indigo-600 rounded-lg"
        >
          Send Reset Token
        </button>

        <button
          onClick={() => router.push("/login")}
          className="w-full mt-4 py-2 border border-gray-700 rounded-lg"
        >
          Back to Login
        </button>
      </div>
    </div>
  );
}