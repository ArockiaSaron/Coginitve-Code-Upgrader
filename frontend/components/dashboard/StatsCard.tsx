export default function StatsCard({
  title,
  value,
}: {
  title: string;
  value: string;
}) {
  return (
    <div className="p-6 rounded-xl bg-[#111827] border border-gray-800">
      <h3 className="text-gray-400 mb-2">{title}</h3>
      <p className="text-2xl font-bold">{value}</p>
    </div>
  );
}