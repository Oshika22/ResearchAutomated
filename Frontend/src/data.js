// src/data.js
export const stages = [
  { 
    id: "domain", 
    name: "Domain Detection", 
    desc: "Analyze and identify domain context", 
    status: "done",
    icon: "layers",
    col: 1, row: 1,
    details: {
      domainText: "Domain identified as Healthcare with focus on AI-driven diagnostics and patient data analysis.",
      inputRaw: "User input, requirements docs",
      outputRaw: "Healthcare, AI-driven diagnostics",
    }
  },
  { 
    id: "dataset", 
    name: "Dataset Analysis", 
    desc: "Identify and analyze available datasets", 
    status: "done",
    icon: "search",
    col: 2, row: 1,
    details: {
      domainText: "Datasets selected: Medical Images, Patient Records (EHR). Analyzing metadata.",
      inputRaw: "Healthcare context",
      outputRaw: "3 datasets identified, 2M+ records",
    }
  },
  { 
    id: "gap", 
    name: "Gap Analysis", 
    desc: "Identify missing components", 
    status: "running",
    icon: "zap",
    col: 2, row: 2,
    details: {
      domainText: "Calculating gap score. Significant gaps found in dataset labeling.",
      inputRaw: "Metadata, Capabilites",
      outputRaw: "5 gaps identified, 3 critical",
    }
  },
  { 
    id: "suggestion", 
    name: "Problem Suggestion", 
    desc: "AI-generated problem statements", 
    status: "idle",
    icon: "lightbulb",
    col: 3, row: 1,
  },
  { 
    id: "selection", 
    name: "Problem Selection", 
    desc: "Choose the best approach", 
    status: "idle",
    icon: "target",
    col: 4, row: 1,
  },
];