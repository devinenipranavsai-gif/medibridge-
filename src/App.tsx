import React, { useState } from "react";
import { Header } from "./components/Header";
import { AITriageView } from "./components/AITriageView";
import { DirectoryView } from "./components/DirectoryView";
import { AppointmentSimulator } from "./components/AppointmentSimulator";
import { ConsentPrivacyView } from "./components/ConsentPrivacyView";
import { EmergencyTrackerView } from "./components/EmergencyTrackerView";
import { AnalyticsDashboard } from "./components/AnalyticsDashboard";
import { ArchitectureView } from "./components/ArchitectureView";

export default function App() {
  const [activeTab, setActiveTab] = useState("ai_triage");

  return (
    <div className="min-h-screen bg-slate-950 text-slate-200 flex flex-col font-sans selection:bg-sky-500 selection:text-slate-950">
      <Header activeTab={activeTab} setActiveTab={setActiveTab} />

      <main className="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-6">
        {activeTab === "ai_triage" && <AITriageView />}
        {activeTab === "directory" && <DirectoryView />}
        {activeTab === "appointments" && <AppointmentSimulator />}
        {activeTab === "consent" && <ConsentPrivacyView />}
        {activeTab === "emergency" && <EmergencyTrackerView />}
        {activeTab === "analytics" && <AnalyticsDashboard />}
        {activeTab === "architecture" && <ArchitectureView />}
      </main>

      <footer className="border-t border-slate-800 bg-slate-950/95 py-3 px-4 sm:px-8 text-slate-500 text-[11px] font-mono">
        <div className="max-w-7xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-2">
          <div className="flex items-center gap-4">
            <span className="flex items-center gap-1.5">
              <span className="w-1.5 h-1.5 rounded-full bg-emerald-500"></span>
              <span>API_V1_STATUS: HEALTHY</span>
            </span>
            <span className="text-slate-700 hidden sm:inline">|</span>
            <span>AUTH: JWT_ARGON2_ACTIVE</span>
          </div>
          <div>
            <span>UVICORN WORKER #00124 • UPTIME: 218:44:10</span>
          </div>
        </div>
      </footer>
    </div>
  );
}
