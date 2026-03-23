"use client";

export default function DiffViewer({ diff }: { diff: string[] }) {
  const lines: any[] = [];

  let removed: string[] = [];
  let added: string[] = [];

  // 🔥 SAME LOGIC AS SIDE-BY-SIDE (IMPORTANT)
  const isNoise = (line: string) => {
    return (
      line.startsWith("---") ||
      line.startsWith("+++") ||
      line.startsWith("@@") ||
      /^[+-]?[a-zA-Z]+$/.test(line) // removes +java, -python etc
    );
  };

  const flush = () => {
    const max = Math.max(removed.length, added.length);

    for (let i = 0; i < max; i++) {
      const left = removed[i] || "";
      const right = added[i] || "";

      if (left) {
        lines.push({
          text: left,
          type: "removed",
        });
      }

      if (right) {
        lines.push({
          text: right,
          type: "added",
        });
      }
    }

    removed = [];
    added = [];
  };

  diff.forEach((line) => {
    if (isNoise(line)) return;

    if (line.startsWith("-")) {
      removed.push(line.substring(1));
    } else if (line.startsWith("+")) {
      added.push(line.substring(1));
    } else {
      flush();
      lines.push({
        text: line,
        type: "same",
      });
    }
  });

  flush();

  return (
    <div className="bg-[#111827] border border-gray-700 rounded-lg overflow-hidden text-sm font-mono">

      {lines.map((line, i) => (
        <div
          key={i}
          className={`px-4 py-1 whitespace-pre flex ${
            line.type === "added"
              ? "bg-green-900/30 text-green-400"
              : line.type === "removed"
              ? "bg-red-900/30 text-red-400"
              : "text-gray-300"
          }`}
        >
          {/* + / - indicator */}
          <span className="w-6 text-gray-500">
            {line.type === "added"
              ? "+"
              : line.type === "removed"
              ? "-"
              : ""}
          </span>

          {/* actual code */}
          <span>{line.text || " "}</span>
        </div>
      ))}
    </div>
  );
}