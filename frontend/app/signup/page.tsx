"use client";

import { useState } from "react";
import { signupUser } from "@/services/authService";
import { useRouter } from "next/navigation";
import Logo from "@/components/common/Logo";

export default function SignupPage() {
  const router = useRouter();

  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSignup = async () => {
  //  Frontend validation FIRST
  if (!name || !email || !password) {
    setError("All fields are required");
    return;
  }

  try {
    setLoading(true);
    setError("");

    await signupUser(name, email, password);

    alert("Account created successfully!");

    setTimeout(() => {
      router.push("/login");
    }, 1000);

  } catch (err: any) {
    let message = "Signup failed";

    const detail = err?.detail;

    if (Array.isArray(detail)) {
      message = detail.map((e: any) => e.msg).join(", ");
    } else if (typeof detail === "string") {
      message = detail;
    }

    setError(message);

  } finally {
    //  ALWAYS STOP LOADING
    setLoading(false);
  }
};

  return (
    <div className="min-h-screen flex items-center justify-center bg-[#0B0F19] text-white">

      <div className="w-full max-w-md p-8 rounded-xl border border-gray-800 bg-[#111827]">
      <div className="flex justify-center mb-6">
          <Logo size={50} />
        </div>
        <h2 className="text-2xl font-bold mb-6 text-center">Create Account</h2>

        {/* Error */}
        {error && (
        <div className="mb-4 p-3 rounded-lg bg-red-500/10 border border-red-500 text-red-400 text-sm text-center">
            {error}
        </div>
        )}

        <input
          type="text"
          placeholder="Name"
          className="w-full p-3 mb-4 rounded-lg bg-black border border-gray-700"
          value={name}
          onChange={(e) => setName(e.target.value)}
        />

        <input
          type="email"
          placeholder="Email"
          className="w-full p-3 mb-4 rounded-lg bg-black border border-gray-700"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
        />

        <div className="relative mb-6">
          <input
            type={showPassword ? "text" : "password"}
            placeholder="Password"
            className="w-full p-3 rounded-lg bg-black border border-gray-700 pr-12"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
          />

          {/* 👁️ Eye Button */}
          <button
            type="button"
            onClick={() => setShowPassword(!showPassword)}
            className="absolute right-3 top-1/2 transform -translate-y-1/2 text-gray-400 hover:text-white"
          >
            {showPassword ? "🙈" : "👁️"}
          </button>
        </div>

        <button
          onClick={handleSignup}
          disabled={loading}
          className="w-full py-3 bg-indigo-600 rounded-lg hover:bg-indigo-700 transition mb-4"
        >
          {loading ? "Creating..." : "Signup"}
        </button>

        {/* Already have account */}
        <p className="text-center text-gray-400 text-sm mb-4">
          Already have an account?{" "}
          <span
            onClick={() => router.push("/login")}
            className="text-indigo-400 cursor-pointer hover:underline"
          >
            Login
          </span>
        </p>

        {/*  Back to landing */}
        <button
          onClick={() => router.push("/")}
          className="w-full py-2 border border-gray-700 rounded-lg hover:bg-gray-800 transition"
        >
          Back to Home
        </button>

      </div>
    </div>
  );
}