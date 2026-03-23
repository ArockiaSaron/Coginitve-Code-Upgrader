"use client";

import { useEffect, useRef } from "react";
import mermaid from "mermaid";

export default function DiagramViewer({ chart }: { chart: string }) {
  const ref = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!chart || !ref.current) return;

    mermaid.initialize({
      startOnLoad: false,
      theme: "dark",
    });

    try {
      let formatted = chart;

      // Fix escaped newline
      formatted = formatted.replace(/\\n/g, "\n");

      // Force proper Mermaid structure
      if (!formatted.includes("\n")) {
        formatted = formatted
          .replace("flowchart TD", "flowchart TD\n")
          .replace(/\s([A-Z]+\[)/g, "\n$1")
          .replace(/\s-->/g, "\n-->");
      }

      const id = "mermaid-" + Math.random().toString(36).substring(2, 9);

      mermaid.render(id, formatted).then(({ svg }) => {
        if (ref.current) {
          ref.current.innerHTML = svg;
        }
      });

    } catch (err) {
      console.error("Mermaid render error:", err);
      ref.current.innerText = "Diagram failed to render";
    }
  }, [chart]);

  return (
    <div className="bg-black p-4 rounded-lg overflow-auto">
      <div ref={ref} />
    </div>
  );
}