import React from "react";
import { Activity, ShieldAlert, HeartPulse, Hospital, Users, Lock, BarChart3, Database } from "lucide-react";

interface HeaderProps {
  activeTab: string;
  setActiveTab: (tab: string) => void;
}

export const Header: React.FC<HeaderProps> = ({ activeTab, setActiveTab }) => {
  const navItems = [
    { id: "ai_triage", label: "AI Clinical Triage", icon: HeartPulse, phase: "P7" },
    { id: "directory", label: "Registry & Beds", icon: Hospital, phase: "P2" },
    { id: "appointments", label: "DB Row Locks", icon: Users, phase: "P3" },
    { id: "consent", label: "Consent Trail", icon: Lock, phase: "P4" },
    { id: "emergency", label: "Emergency GPS", icon: ShieldAlert, phase: "P5" },
    { id: "analytics", label: "Analytics Engine", icon: BarChart3, phase: "P8" },
    { id: "architecture", label: "Backend Specs", icon: Database, phase: "P9" },
  ];

  return (
    <header className="bg-slate-950 border-b border-slate-800 sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between py-4">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 bg-sky-500 rounded-lg flex items-center justify-center font-bold text-slate-950 text-xl shadow-sm">
              M
            </div>
            <div>
              <div className="flex items-center space-x-2">
                <h1 className="text-xl font-bold tracking-tight text-white leading-tight">
                  MediBridge AI <span className="text-sky-500">Backend</span>
                </h1>
                <span className="hidden sm:inline-block px-2 py-0.5 text-[10px] font-mono font-bold bg-sky-500/10 text-sky-400 border border-sky-500/20 rounded">
                  v1.0.4-stable
                </span>
              </div>
              <p className="text-xs text-slate-500 font-mono">FastAPI + PostgreSQL • Build Phase 9/9</p>
            </div>
          </div>

          <div className="flex items-center gap-3">
            <div className="flex items-center gap-2 bg-slate-900/90 px-3 py-1.5 rounded-md border border-slate-800">
              <div className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></div>
              <span className="text-xs font-mono text-emerald-400 hidden sm:inline">DB_CONNECTED: POSTGRESQL</span>
              <span className="text-xs font-mono text-emerald-400 sm:hidden">POSTGRES</span>
            </div>
            <div className="hidden md:block text-xs font-mono text-slate-400 bg-slate-900/60 px-2.5 py-1.5 rounded border border-slate-800/80">
              LATENCY: 14ms
            </div>
          </div>
        </div>

        {/* Bento Nav Tabs */}
        <div className="flex overflow-x-auto py-2.5 space-x-1.5 border-t border-slate-800/80 no-scrollbar">
          {navItems.map((item) => {
            const Icon = item.icon;
            const isActive = activeTab === item.id;
            return (
              <button
                key={item.id}
                onClick={() => setActiveTab(item.id)}
                className={`flex items-center space-x-2 px-3 py-2 rounded-lg text-xs whitespace-nowrap font-medium transition-all ${
                  isActive
                    ? "bg-sky-500 text-slate-950 font-bold shadow"
                    : "text-slate-400 hover:text-slate-200 bg-slate-900/40 hover:bg-slate-900 border border-slate-800/80"
                }`}
              >
                <span className={`text-[10px] font-mono px-1 rounded ${isActive ? "bg-slate-950/20 text-slate-950 font-bold" : "text-slate-500"}`}>
                  {item.phase}
                </span>
                <Icon className="w-3.5 h-3.5" />
                <span>{item.label}</span>
              </button>
            );
          })}
        </div>
      </div>
    </header>
  );
};
