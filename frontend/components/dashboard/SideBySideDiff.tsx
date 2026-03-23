"use client";

import { useRef } from "react";
import { Prism as SyntaxHighlighter } from "react-syntax-highlighter";
import { vscDarkPlus } from "react-syntax-highlighter/dist/esm/styles/prism";

export default function SideBySideDiff({ diff }: { diff: string[] }) {
  const leftRef = useRef<HTMLDivElement>(null);
  const rightRef = useRef<HTMLDivElement>(null);

  //  SYNC SCROLL
  const handleScroll = (source: "left" | "right") => {
    if (source === "left" && rightRef.current && leftRef.current) {
      rightRef.current.scrollTop = leftRef.current.scrollTop;
    }

    if (source === "right" && leftRef.current && rightRef.current) {
      leftRef.current.scrollTop = rightRef.current.scrollTop;
    }
  };

  const rows: any[] = [];

  let removed: string[] = [];
  let added: string[] = [];

  const isNoise = (line: string) => {
    return (
      line.startsWith("---") ||
      line.startsWith("+++") ||
      line.startsWith("@@") ||
      /^[+-]?[a-zA-Z]+$/.test(line)
    );
  };

  const flush = () => {
    const max = Math.max(removed.length, added.length);

    for (let i = 0; i < max; i++) {
      const left = removed[i] || "";
      const right = added[i] || "";

      rows.push({
        left,
        right,
        type:
          left && right
            ? "changed"
            : left
            ? "removed"
            : "added",
      });
    }

    removed = [];
    added = [];
  };

  diff.forEach((line) => {
    if (isNoise(line)) return;

    if (line.startsWith("-")) removed.push(line.substring(1));
    else if (line.startsWith("+")) added.push(line.substring(1));
    else {
      flush();
      rows.push({ left: line, right: line, type: "same" });
    }
  });

  flush();

  return (
    <div className="grid grid-cols-2 gap-4">

      {/* ORIGINAL */}
      <div className="border border-gray-700 rounded-lg flex flex-col h-[500px]">
        <div className="bg-gray-800 px-3 py-2 text-xs text-gray-400">
          Original
        </div>

        <div
          ref={leftRef}
          onScroll={() => handleScroll("left")}
          className="flex-1 overflow-auto"
        >
          {rows.map((row, i) => (
            <div
              key={i}
              className={`flex ${
                row.type === "removed"
                  ? "bg-red-900/30"
                  : row.type === "changed"
                  ? "bg-yellow-900/20"
                  : ""
              }`}
            >
              <span className="w-10 text-gray-500 px-2">{i + 1}</span>

              <div className="flex-1 min-w-0">
                <SyntaxHighlighter
                  language="javascript"
                  style={vscDarkPlus}
                  customStyle={{
                    background: "transparent",
                    margin: 0,
                    padding: "4px",
                  }}
                  wrapLongLines
                >
                  {row.left || " "}
                </SyntaxHighlighter>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* UPDATED */}
      <div className="border border-gray-700 rounded-lg flex flex-col h-[500px]">
        <div className="bg-gray-800 px-3 py-2 text-xs text-gray-400">
          Updated
        </div>

        <div
          ref={rightRef}
          onScroll={() => handleScroll("right")}
          className="flex-1 overflow-auto"
        >
          {rows.map((row, i) => (
            <div
              key={i}
              className={`flex ${
                row.type === "added"
                  ? "bg-green-900/30"
                  : row.type === "changed"
                  ? "bg-yellow-900/20"
                  : ""
              }`}
            >
              <span className="w-10 text-gray-500 px-2">{i + 1}</span>

              <div className="flex-1 min-w-0">
                <SyntaxHighlighter
                  language="javascript"
                  style={vscDarkPlus}
                  customStyle={{
                    background: "transparent",
                    margin: 0,
                    padding: "4px",
                  }}
                  wrapLongLines
                >
                  {row.right || " "}
                </SyntaxHighlighter>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}