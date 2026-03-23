"use client";

import { motion } from "framer-motion";
import Logo from "@/components/common/Logo";

export default function Hero() {
  return (
    <section className="flex flex-col items-center justify-center text-center px-6 py-32">
  
      <motion.h2
        initial={{ opacity: 0, y: 40 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.8 }}
        className="text-5xl md:text-6xl font-bold leading-tight mb-6"
      >
        <span className="bg-gradient-to-r from-indigo-400 to-purple-500 bg-clip-text text-transparent">
          AI Powered
        </span>{" "}
        Code Modernization
      </motion.h2>

      <motion.p
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 0.3 }}
        className="text-gray-400 max-w-2xl mb-10 text-lg"
      >
        Analyze, upgrade and modernize legacy codebases using artificial
        intelligence.
      </motion.p>

    </section>
  );
}