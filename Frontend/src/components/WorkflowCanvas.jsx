import React, { useState, useRef, useLayoutEffect } from 'react';
import WorkflowNode from './WorkFlowNode';
import WorkflowConnector from './WorkflowConnector';

export default function WorkflowCanvas() {
  const [activeNode, setActiveNode] = useState(null);
  const [connections, setConnections] = useState([]);
  
  // Container ref for coordinate calculation
  const containerRef = useRef(null);
  
  // Object to store refs for every node dynamically
  const nodeRefs = useRef({});

  const stages = [
    { id: "domain", title: "Domain Detection", status: "completed", col: 1, row: 1 },
    { id: "dataset", title: "Dataset Analysis", status: "completed", col: 2, row: 1 },
    { id: "gap", title: "Gap Analysis", status: "running", col: 2, row: 2 },
    { id: "suggestion", title: "PS Suggestion", status: "idle", col: 3, row: 1 },
    { id: "selection", title: "Problem Selection", status: "idle", col: 4, row: 1 },
  ];

  const updateConnections = () => {
    if (!containerRef.current) return;
    const containerRect = containerRef.current.getBoundingClientRect();
    
    const newConnections = [];

    // Helper to calculate start/end for a pair of IDs
    const getLink = (fromId, toId) => {
      const fromEl = nodeRefs.current[fromId];
      const toEl = nodeRefs.current[toId];
      if (fromEl && toEl) {
        const r1 = fromEl.getBoundingClientRect();
        const r2 = toEl.getBoundingClientRect();
        return {
          start: { x: r1.right - containerRect.left, y: r1.top + r1.height / 2 - containerRect.top },
          end: { x: r2.left - containerRect.left, y: r2.top + r2.height / 2 - containerRect.top },
          status: stages.find(s => s.id === toId)?.status
        };
      }
      return null;
    };

    // Define the graph edges based on your .ipynb
    const edges = [
      ["domain", "dataset"],
      ["domain", "gap"],
      ["dataset", "suggestion"],
      ["gap", "suggestion"],
      ["suggestion", "selection"]
    ];

    edges.forEach(([from, to]) => {
      const link = getLink(from, to);
      if (link) newConnections.push({ id: `${from}-${to}`, ...link });
    });

    setConnections(newConnections);
  };

  useLayoutEffect(() => {
    // Timeout ensures DOM has finished expanding before measuring
    const timer = setTimeout(updateConnections, 50);
    window.addEventListener('resize', updateConnections);
    return () => {
      clearTimeout(timer);
      window.removeEventListener('resize', updateConnections);
    };
  }, [activeNode]);

  return (
    <div ref={containerRef} className="relative min-h-full min-w-max bg-[#030213] p-20 overflow-auto">
      {/* Background Grid */}
      <div className="absolute inset-0 opacity-10 pointer-events-none" 
           style={{ backgroundImage: 'radial-gradient(#ffffff 1px, transparent 1px)', backgroundSize: '40px 40px' }} />

      {/* Render all connections */}
      {connections.map(conn => (
        <WorkflowConnector 
          key={conn.id} 
          start={conn.start} 
          end={conn.end} 
          status={conn.status} 
        />
      ))}

      {/* Node Layout - Using Grid for the Fork */}
      <div className="relative min-h-full w-max z-10 grid grid-cols-[320px_320px_320px_320px] gap-x-32 gap-y-10 items-start">
        
        {/* Domain - Column 1 */}
        <div 
          ref={el => nodeRefs.current['domain'] = el} 
          className="col-start-1 row-start-1 mt-24"
        >
          <WorkflowNode 
            title="Domain Detection" status="completed" 
            isActive={activeNode === 'domain'} onClick={() => setActiveNode('domain')}
          />
        </div>

        {/* Dataset - Column 2 Top */}
        <div ref={el => nodeRefs.current['dataset'] = el} className="col-start-2 row-start-1">
          <WorkflowNode 
            title="Dataset Analysis" status="completed"
            isActive={activeNode === 'dataset'} onClick={() => setActiveNode('dataset')}
          />
        </div>

        {/* Gap - Column 2 Bottom */}
        <div ref={el => nodeRefs.current['gap'] = el} className="col-start-2 row-start-2">
          <WorkflowNode 
            title="Gap Analysis" status="running"
            isActive={activeNode === 'gap'} onClick={() => setActiveNode('gap')}
          />
        </div>

        {/* Suggestion - Column 3 */}
        <div 
          ref={el => nodeRefs.current['suggestion'] = el} 
          className="col-start-3 row-start-1 mt-24"
        >
          <WorkflowNode 
            title="PS Suggestion" status="idle"
            isActive={activeNode === 'suggestion'} onClick={() => setActiveNode('suggestion')}
          />
        </div>

        {/* Selection - Column 4 */}
        <div 
          ref={el => nodeRefs.current['selection'] = el} 
          className="col-start-4 row-start-1 mt-24"
        >
          <WorkflowNode 
            title="Problem Selection" status="idle"
            isActive={activeNode === 'selection'} onClick={() => setActiveNode('selection')}
          />
        </div>

      </div>
    </div>
  );
}