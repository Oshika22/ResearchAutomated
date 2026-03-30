import React, { useState } from 'react';
import Sidebar from "../components/Sidebar";
import WorkflowCanvas from "../components/WorkflowCanvas";
import RightPanel from "../components/RightPanel";
import { stages } from '../data'; // Import the shared data

export default function Dashboard() {
  // Central State: The single source of truth for the entire UI
  const [activeStageId, setActiveStageId] = useState("domain");

  // Get the data for the currently selected stage to show in RightPanel
  const activeStageData = stages.find(s => s.id === activeStageId);

  return (
    <div className="h-screen w-full flex flex-col bg-[#0B0F1A] text-white overflow-hidden">
      {/* Topbar */}
      <div className="h-16 shrink-0 flex items-center justify-between px-6 border-b border-gray-800">
        <h1 className="font-bold">Medical AI Diagnostics Pipeline</h1>
      </div>

      <div className="flex flex-1 min-h-0 overflow-hidden relative">
        {/* SIDEBAR: Passes the active ID and the change handler */}
        <div className="w-80 shrink-0 border-r border-gray-800 bg-[#0B0F1A]">
          <Sidebar 
            activeStageId={activeStageId} 
            onStageSelect={setActiveStageId} 
          />
        </div>

        {/* CANVAS: When a card is clicked, it updates the central state */}
        <div className="flex-1 overflow-x-auto overflow-y-auto bg-[#030213] min-w-0 custom-scrollbar">
          <WorkflowCanvas 
            activeStageId={activeStageId} 
            onNodeClick={setActiveStageId} 
          />
        </div>

        {/* RIGHT PANEL: Displays details for the current activeStageId */}
        <RightPanel stageData={activeStageData} />
      </div>
    </div>
  );
}