import React, { useState } from 'react';
import { CheckCircle2, FileText, Code2, BarChart3, Clock3 } from 'lucide-react';

export default function RightPanel({ stageData }) {
  const [activeTab, setActiveTab] = useState("Output");

  // If no stage is selected, show nothing
  if (!stageData || !stageData.details) {
    return (
      <div className="w-96 border-l border-gray-800 bg-[#0B0F1A] shrink-0 p-8 flex flex-col items-center justify-center text-center">
        <Clock3 className="w-12 h-12 text-gray-700 mb-4" />
        <h2 className="text-xl font-bold text-gray-600">Pipeline Idle</h2>
        <p className="text-sm text-gray-700 mt-2">Select a completed or running stage to view output details, JSON, and AI insights.</p>
      </div>
    );
  }

  const { title, details, status } = stageData;
  const isCompleted = status === "done";
  const tabs = [
    { name: "Output", icon: <FileText size={16} /> },
    { name: "JSON", icon: <Code2 size={16} /> },
    { name: "Insights", icon: <BarChart3 size={16} /> },
  ];

  return (
    <div className="w-96 border-l border-gray-800 bg-[#030213] shrink-0 p-6 flex flex-col overflow-hidden relative z-30">
      
      {/* Header matching image 1 */}
      <div className="flex items-center justify-between mb-3 mt-1">
        <h2 className="text-xl font-bold tracking-tight">{title}</h2>
        {isCompleted && (
          <CheckCircle2 className="w-5 h-5 text-emerald-500" />
        )}
      </div>
      <p className="text-sm text-gray-400 mb-6">Analyze and identify domain context</p>
      
      {/* Tab Selector matching image 1 */}
      <div className="bg-[#0f1117] p-1 rounded-xl flex gap-1 border border-gray-800/30 mb-6">
        {tabs.map(tab => {
          const isActive = activeTab === tab.name;
          return (
            <button
              key={tab.name}
              onClick={() => setActiveTab(tab.name)}
              className={`flex-1 flex items-center justify-center gap-2.5 py-2.5 text-xs font-bold rounded-lg transition-colors
                ${isActive ? 'bg-[#1c1f26] text-white shadow-sm' : 'text-gray-500 hover:text-gray-300'}
              `}
            >
              {tab.icon} {tab.name}
            </button>
          );
        })}
      </div>

      {/* Content Area */}
      {activeTab === "Output" && (
        <div className="flex-1 overflow-y-auto space-y-6 pr-1 custom-scrollbar">
          
          {/* Main Domain identified box matching image 1 */}
          <div className="bg-[#0f1117] p-5 rounded-xl border border-gray-800 shadow-[0_0_20px_rgba(168,85,247,0.05)]">
            <p className="text-sm text-gray-200 leading-relaxed font-medium">
              {details.domainText}
            </p>
          </div>

          {/* INPUT DATA Box matching image 1 */}
          <div>
            <h3 className="text-[11px] font-black uppercase tracking-[0.15em] text-gray-600 mb-2 px-1">Input Data</h3>
            <div className="bg-[#0f1117] p-4 rounded-lg border border-gray-800">
              <p className="text-xs text-gray-400 font-medium">{details.inputRaw}</p>
            </div>
          </div>

          {/* OUTPUT SUMMARY Box matching image 1 */}
          <div>
            <h3 className="text-[11px] font-black uppercase tracking-[0.15em] text-gray-600 mb-2 px-1">Output Summary</h3>
            <div className="bg-[#0f1117] p-4 rounded-lg border border-gray-800">
              <p className="text-xs text-gray-400 font-medium">{details.outputRaw}</p>
            </div>
          </div>

        </div>
      )}

      {/* Placeholder for other tabs */}
      {activeTab === "JSON" && (
        <div className="flex-1 bg-[#0f1117] p-4 rounded-lg border border-gray-800 font-mono text-[11px] text-gray-400 overflow-auto custom-scrollbar">
          <pre>{JSON.stringify(details, null, 2)}</pre>
        </div>
      )}
      
      {activeTab === "Insights" && (
        <div className="flex-1 flex items-center justify-center text-center text-gray-600">
          <BarChart3 className="w-12 h-12 text-gray-700 mb-4" />
          <h2 className="text-lg font-bold text-gray-600">AI Insights</h2>
          {/* Add charts/insights here */}
        </div>
      )}

    </div>
  );
}