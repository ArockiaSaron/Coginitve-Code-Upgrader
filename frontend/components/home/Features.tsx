export default function Features() {
  return (
    <section className="px-8 pb-20 grid grid-cols-1 md:grid-cols-3 gap-6">

      <div className="p-6 rounded-xl border border-gray-800 bg-[#111827] hover:border-indigo-500 transition hover:scale-[1.02]">
        <h3 className="text-xl font-semibold mb-2">AI Code Analysis</h3>
        <p className="text-gray-400">
          Automatically analyze legacy systems and detect technical debt using AI models.
        </p>
      </div>

      <div className="p-6 rounded-xl border border-gray-800 bg-[#111827] hover:border-indigo-500 transition hover:scale-[1.02]">
        <h3 className="text-xl font-semibold mb-2">Architecture Insights</h3>
        <p className="text-gray-400">
          Generate architecture diagrams and visualize dependencies instantly.
        </p>
      </div>

      <div className="p-6 rounded-xl border border-gray-800 bg-[#111827] hover:border-indigo-500 transition hover:scale-[1.02]">
        <h3 className="text-xl font-semibold mb-2">Automated Upgrades</h3>
        <p className="text-gray-400">
          Upgrade frameworks, libraries, and code structures with AI assistance.
        </p>
      </div>

    </section>
  );
}