export default function WorkflowConnector({ start, end, status }) {
  // If start is 0, don't render yet to avoid the "top-left" jump
  if (start.x === 0) return null;

  const midX = start.x + (end.x - start.x) / 2;
  // This draws the elbow path
  const pathData = `M ${start.x} ${start.y} L ${midX} ${start.y} L ${midX} ${end.y} L ${end.x} ${end.y}`;

  return (
    <svg className="absolute top-0 left-0 w-full h-full pointer-events-none overflow-visible z-0">
      <path d={pathData} fill="none" stroke="#a855f7" strokeWidth="2" className="opacity-30" />
      <circle r="3" fill="white">
        <animateMotion path={pathData} dur="3s" repeatCount="indefinite" />
      </circle>
    </svg>
  );
}