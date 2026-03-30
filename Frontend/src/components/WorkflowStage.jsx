import React from 'react';
import { CheckCircle2, Circle, Loader2 } from 'lucide-react';

export default function WorkflowStage({ 
  title, 
  description, 
  status, 
  isActive, 
  onClick 
}) {
  
  // Icon selector based on status
  const getStatusIcon = () => {
    switch (status) {
      case "completed":
        return <CheckCircle2 className="w-5 h-5 text-emerald-500" />;
      case "running":
        return <Loader2 className="w-5 h-5 text-purple-500 animate-spin" />;
      default:
        return <Circle className="w-5 h-5 text-gray-700" />;
    }
  };

  return (
    <div
      onClick={onClick}
      className={`
        w-full p-4 rounded-xl cursor-pointer transition-all duration-200 border group
        /* Normal State */
        bg-transparent border-transparent
        /* Hover State (Matches your 1st image) */
        hover:bg-[#11141d] hover:border-gray-800
        /* Clicked/Active State (Matches your 2nd image) */
        ${isActive ? '!bg-[#0f1117] !border-purple-500/30 shadow-[0_0_20px_rgba(168,85,247,0.1)]' : ''}
      `}
    >
      <div className="flex items-start gap-4">
        {/* Left Status Icon */}
        <div className="mt-1 shrink-0">
          {getStatusIcon()}
        </div>

        {/* Text Content */}
        <div className="flex-1 min-w-0">
          <h3 className={`
            text-[14px] font-bold transition-colors
            ${isActive ? 'text-white' : 'text-gray-300 group-hover:text-white'}
          `}>
            {title}
          </h3>
          <p className="text-[12px] text-gray-500 mt-1 leading-relaxed line-clamp-2">
            {description}
          </p>
        </div>
      </div>

      {/* Purple glow indicator on the left for Active nodes */}
      {isActive && (
        <div className="absolute left-0 top-1/2 -translate-y-1/2 w-[2px] h-8 bg-purple-500 rounded-full shadow-[0_0_8px_rgba(168,85,247,0.6)]" />
      )}
    </div>
  );
}