export default function NodeCard({ title, status, input, output }) {
  return (
    <div className="bg-[#111827] border border-gray-700 rounded-xl p-4 w-72 shadow-lg">
      
      {/* Header */}
      <div className="flex justify-between items-center mb-3">
        <h3 className="font-semibold">{title}</h3>
        <span className="text-xs px-2 py-1 rounded bg-green-600">
          {status}
        </span>
      </div>

      {/* Input */}
      <div className="mb-2">
        <p className="text-xs text-gray-400">INPUT</p>
        <p className="text-sm">{input}</p>
      </div>

      {/* Output */}
      <div>
        <p className="text-xs text-gray-400">OUTPUT</p>
        <p className="text-sm">{output}</p>
      </div>
    </div>
  );
}