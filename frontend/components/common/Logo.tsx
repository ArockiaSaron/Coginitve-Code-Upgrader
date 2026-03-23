"use client";

import Image from "next/image";
import { useRouter } from "next/navigation";

export default function Logo({ size = 40 }: { size?: number }) {
  const router = useRouter();

  return (
    <div
      className="flex items-center gap-3 cursor-pointer select-none"
      onClick={() => router.replace("/")}
    >
      {/* Logo Image */}
      <Image
        src="/logo_CCU.png"
        alt="Cognitive Code Upgrader"
        width={size}
        height={size}
        className="rounded-md"
      />

      {/* Text */}
      <span className="text-lg font-semibold tracking-wide">
        Cognitive Code Upgrader
      </span>
    </div>
  );
}