import React, { useState } from 'react';
import WorkflowStage from "./WorkflowStage";
import { LayoutDashboard, Clock } from "lucide-react";

const steps = [
  { id: "1", name: "Domain Detection", desc: "Analyze and identify domain context", status: "completed" },
  { id: "2", name: "Dataset Analysis", desc: "Identify and analyze available datasets", status: "completed" },
  { id: "3", name: "Gap Analysis", desc: "Identify missing components and requirements", status: "completed" },
  { id: "4", name: "Problem Suggestion", desc: "AI-generated problem statements", status: "running" },
  { id: "5", name: "Problem Selection", desc: "Choose the best approach for the model", status: "idle" },
];

export default function Sidebar() {
  // Track which stage is clicked/active
  const [activeStage, setActiveStage] = useState("4");

  return (
    <div className="w-full h-full flex flex-col bg-[#030213] text-white overflow-hidden">
      
      {/* 1. Header Area */}
      <div className="flex items-center justify-start border-b border-gray-800 p-6 gap-3">
        <div className="w-8 h-8 rounded bg-indigo-600 flex items-center justify-center">
           <div className="w-4 h-4 bg-white rounded-sm rotate-45" />
        </div>
        <h1 className="text-xl font-bold tracking-tight">AI Workflow</h1>
      </div>

      {/* 2. Toggle Area */}
      <div className="p-4">
        <div className="flex bg-[#0f1117] p-1 rounded-xl border border-gray-800">
          <button className="flex-1 flex items-center justify-center gap-2 py-2 text-xs font-bold bg-[#1c1f26] rounded-lg shadow-sm">
            <LayoutDashboard size={14} /> Dashboard
          </button>
          <button className="flex-1 flex items-center justify-center gap-2 py-2 text-xs font-bold text-gray-500">
            <Clock size={14} /> Timeline
          </button>
        </div>
      </div>

      {/* 3. Workflow Stages Label */}
      <div className="px-6 py-2">
        <h2 className="text-[10px] font-black uppercase tracking-[0.2em] text-gray-500">
          Workflow Stages
        </h2>
      </div>

      {/* 4. Mapped List of Stages */}
      <div className="flex-1 overflow-y-auto px-3 space-y-1">
        {steps.map((step) => (
          <WorkflowStage
            key={step.id}
            title={step.name}
            description={step.desc}
            status={step.status}
            isActive={activeStage === step.id}
            onClick={() => setActiveStage(step.id)}
          />
        ))}
      </div>

      {/* 5. Workflow Status Footer */}
      <div className="p-5 border-t border-gray-800 bg-[#030213]">
        <div className="flex items-center justify-between mb-3 px-1">
          <span className="text-[10px] font-bold text-gray-500 uppercase tracking-widest">
            Workflow Status
          </span>
          <span className="text-[10px] font-bold text-purple-400 uppercase tracking-widest animate-pulse">
            Running
          </span>
        </div>
        <div className="h-1.5 w-full bg-[#0f1117] rounded-full overflow-hidden flex">
          <div className="h-full w-[45%] bg-gradient-to-r from-blue-600 via-purple-500 to-emerald-400 rounded-full shadow-[0_0_10px_rgba(168,85,247,0.2)]" />
        </div>
      </div>

    </div>
  );
}