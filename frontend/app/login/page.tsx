"use client";

import { useState, useEffect } from "react";
import { loginUser } from "@/services/authService";
import { useRouter } from "next/navigation";
import { useAuthStore } from "@/store/authStore";
import Logo from "@/components/common/Logo";

export default function LoginPage() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);
  const [showPassword, setShowPassword] = useState(false);
  const [error, setError] = useState("");

  const router = useRouter();
  const setAuth = useAuthStore((state) => state.setAuth);
  const user = useAuthStore((state) => state.user);

  useEffect(() => {
    if (user) {
      router.replace("/dashboard");
    }
  }, [user]);

  const handleLogin = async () => {
    setError("");

    if (!email || !password) {
      setError("Please enter email and password");
      return;
    }

    try {
      setLoading(true);

      const data = await loginUser(email, password);

      setAuth(
        {
          name: data.name,
          role: data.role,
          email: email, // ✅ FIX (store email manually)
        },
        data.access_token
      );

      router.replace("/dashboard");

    } catch (err: any) {
      console.error(err);

      // 🔥 BETTER ERROR HANDLING
      if (err?.response?.data?.detail) {
        setError(err.response.data.detail);
      } else {
        setError("Login failed. Please try again.");
      }

    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-[#0B0F19] text-white">
      <div className="w-full max-w-md p-8 rounded-xl border border-gray-800 bg-[#111827] shadow-xl">

        <div className="flex justify-center mb-6">
          <Logo size={50} />
        </div>

        <h2 className="text-2xl font-bold mb-6 text-center">Login</h2>

        {/* ERROR */}
        {error && (
          <div className="mb-4 p-3 bg-red-500/20 border border-red-500 rounded-md text-sm text-red-400">
            {error}
          </div>
        )}

        {/* EMAIL */}
        <input
          type="email"
          placeholder="Email"
          className="w-full p-3 mb-4 rounded-lg bg-black border border-gray-700 focus:outline-none focus:border-indigo-500"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
        />

        {/* PASSWORD */}
        <div className="relative mb-6">
          <input
            type={showPassword ? "text" : "password"}
            placeholder="Password"
            className="w-full p-3 rounded-lg bg-black border border-gray-700 pr-12 focus:outline-none focus:border-indigo-500"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
          />

          <button
            type="button"
            onClick={() => setShowPassword(!showPassword)}
            className="absolute right-3 top-1/2 -translate-y-1/2 text-gray-400 hover:text-white"
          >
            {showPassword ? "🙈" : "👁️"}
          </button>
        </div>

        {/* FORGOT PASSWORD */}
        <p
          onClick={() => router.push("/forgot-password")}
          className="text-sm text-indigo-400 cursor-pointer mb-6 hover:underline"
        >
          Forgot Password?
        </p>

        {/* LOGIN BUTTON */}
        <button
          onClick={handleLogin}
          disabled={loading}
          className="w-full py-3 bg-indigo-600 rounded-lg hover:bg-indigo-700 transition mb-4 disabled:opacity-50"
        >
          {loading ? "Logging in..." : "Login"}
        </button>

        {/* SIGNUP */}
        <p className="text-center text-gray-400 text-sm mb-4">
          Don’t have an account?{" "}
          <span
            onClick={() => router.push("/signup")}
            className="text-indigo-400 cursor-pointer hover:underline"
          >
            Signup
          </span>
        </p>

        {/* BACK */}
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