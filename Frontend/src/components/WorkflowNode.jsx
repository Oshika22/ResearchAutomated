import React from 'react';
import { CheckCircle2, Loader2, Circle, ArrowRight } from 'lucide-react';

export default function WorkflowNode({ 
  title, 
  description, 
  status, 
  input, 
  output, 
  isActive, 
  onClick 
}) {
  
  // Status Badge Logic
  const renderStatusBadge = () => {
    if (status === "completed") {
      return (
        <div className="flex items-center gap-1 bg-emerald-500/10 border border-emerald-500/20 px-2 py-0.5 rounded-full">
          <CheckCircle2 className="w-3 h-3 text-emerald-500" />
          <span className="text-[10px] font-bold text-emerald-500 uppercase">Completed</span>
        </div>
      );
    }
    if (status === "running") {
      return (
        <div className="flex items-center gap-1 bg-purple-500/10 border border-purple-500/20 px-2 py-0.5 rounded-full">
          <Loader2 className="w-3 h-3 text-purple-500 animate-spin" />
          <span className="text-[10px] font-bold text-purple-400 uppercase">Running</span>
        </div>
      );
    }
    return null;
  };

  return (
    <div 
      onClick={onClick}
      className={`
        relative transition-all duration-300 cursor-pointer font-sans
        ${isActive ? 'w-[400px]' : 'w-[320px]'}
      `}
    >
      {/* Running Glow Effect */}
      {status === "running" && (
        <div className="absolute inset-0 bg-purple-600/20 blur-2xl rounded-3xl animate-pulse" />
      )}

      {/* Main Card */}
      <div className={`
        relative p-6 rounded-3xl border backdrop-blur-md transition-all
        ${isActive 
          ? 'bg-[#0f1117] border-purple-500/40 shadow-[0_0_30px_rgba(168,85,247,0.15)]' 
          : 'bg-[#0b0d13] border-gray-800 hover:border-gray-700 shadow-xl'
        }
      `}>
        
        {/* Top Accent Line (Optional, matches the cyan/purple colors in your image) */}
        <div className={`absolute top-0 left-6 right-6 h-[2px] rounded-full ${status === 'completed' ? 'bg-cyan-400' : 'bg-purple-500'}`} />

        {/* Header Area */}
        <div className="flex items-center justify-between mb-2 mt-1">
          <h3 className="text-lg font-bold text-white tracking-tight">{title}</h3>
          {renderStatusBadge()}
        </div>

        {/* Description */}
        <p className="text-sm text-gray-400 leading-relaxed mb-6">
          {description}
        </p>

        {/* Expanded Content (Matches your Right Image) */}
        {isActive && (
          <div className="space-y-3 animate-in fade-in slide-in-from-top-2 duration-300">
            {/* Input Box */}
            <div className="bg-[#161922] border border-white/5 rounded-xl p-4">
              <div className="flex items-center gap-2 mb-2 text-blue-400">
                <ArrowRight size={14} />
                <span className="text-[10px] font-black uppercase tracking-widest">Input</span>
              </div>
              <p className="text-xs text-gray-300 font-medium">{input}</p>
            </div>

            {/* Output Box */}
            <div className="bg-[#161922] border border-white/5 rounded-xl p-4">
              <div className="flex items-center gap-2 mb-2 text-emerald-400">
                <ArrowRight size={14} />
                <span className="text-[10px] font-black uppercase tracking-widest">Output</span>
              </div>
              <p className="text-xs text-gray-300 font-medium">{output}</p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}