import React from "react";
import { TrendingUp, CalendarCheck, ShieldAlert, BedDouble } from "lucide-react";
import { ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip } from "recharts";

export const AnalyticsDashboard: React.FC = () => {
  const appointmentData = [
    { name: "Completed", value: 68, color: "#38bdf8" },
    { name: "Confirmed", value: 18, color: "#0ea5e9" },
    { name: "Missed/No-Show", value: 8, color: "#f59e0b" },
    { name: "Cancelled", value: 6, color: "#ef4444" }
  ];

  const specialtyUtilizationData = [
    { specialty: "Cardiology", doctors: 6, avgFee: 150 },
    { specialty: "Neurology", doctors: 4, avgFee: 180 },
    { specialty: "Dermatology", doctors: 5, avgFee: 120 },
    { specialty: "Orthopedics", doctors: 4, avgFee: 160 },
    { specialty: "Pediatrics", doctors: 3, avgFee: 110 }
  ];

  return (
    <div className="space-y-4">
      {/* Top Banner Bento */}
      <div className="bg-slate-900/50 border border-slate-800 rounded-xl p-5 flex items-center justify-between">
        <div className="flex items-center gap-2">
          <div className="w-2 h-2 rounded-full bg-sky-500"></div>
          <h2 className="text-xs font-bold uppercase tracking-widest text-slate-500">
            Phase 6: Clinical & Operational Metrics (Pandas Engine)
          </h2>
        </div>
        <span className="text-[10px] font-mono text-sky-400 bg-sky-500/10 px-2 py-0.5 border border-sky-500/20 rounded">
          PANDAS_AGGREGATE_ACTIVE
        </span>
      </div>

      {/* Top Stat Bento Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="bg-slate-900/50 border border-slate-800 rounded-xl p-4 flex flex-col justify-between">
          <div className="flex items-center justify-between">
            <span className="text-[10px] font-mono uppercase text-slate-500">Completion Rate</span>
            <CalendarCheck className="w-4 h-4 text-sky-400" />
          </div>
          <p className="text-2xl font-mono font-bold text-white mt-2">68.0%</p>
          <span className="text-[10px] font-mono text-emerald-400 mt-1">+4.2% vs last month</span>
        </div>

        <div className="bg-slate-900/50 border border-slate-800 rounded-xl p-4 flex flex-col justify-between">
          <div className="flex items-center justify-between">
            <span className="text-[10px] font-mono uppercase text-slate-500">No-Show / Missed</span>
            <TrendingUp className="w-4 h-4 text-amber-400" />
          </div>
          <p className="text-2xl font-mono font-bold text-white mt-2">8.0%</p>
          <span className="text-[10px] font-mono text-sky-400 mt-1">-2.5% reduction</span>
        </div>

        <div className="bg-slate-900/50 border border-slate-800 rounded-xl p-4 flex flex-col justify-between">
          <div className="flex items-center justify-between">
            <span className="text-[10px] font-mono uppercase text-slate-500">Bed Occupancy</span>
            <BedDouble className="w-4 h-4 text-sky-400" />
          </div>
          <p className="text-2xl font-mono font-bold text-white mt-2">78.4%</p>
          <span className="text-[10px] font-mono text-slate-500 mt-1">145 available</span>
        </div>

        <div className="bg-slate-900/50 border border-slate-800 rounded-xl p-4 flex flex-col justify-between">
          <div className="flex items-center justify-between">
            <span className="text-[10px] font-mono uppercase text-slate-500">Ambulance SLA</span>
            <ShieldAlert className="w-4 h-4 text-rose-400" />
          </div>
          <p className="text-2xl font-mono font-bold text-white mt-2">7.8 MIN</p>
          <span className="text-[10px] font-mono text-emerald-400 mt-1">Under 8-min target</span>
        </div>
      </div>

      {/* Analytics Charts Bento */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        {/* Appointment Status Breakdown */}
        <div className="bg-slate-900/50 border border-slate-800 rounded-xl p-5">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-xs font-bold uppercase tracking-widest text-slate-400 font-mono">
              Appointment Outcomes (Pandas Vectorized)
            </h3>
            <span className="text-[10px] text-slate-500 font-mono">N=100 RECORDS</span>
          </div>

          <div className="h-60 bg-slate-950 p-3 rounded-lg border border-slate-800/80">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={appointmentData}>
                <XAxis dataKey="name" stroke="#64748b" fontSize={10} fontVariant="mono" />
                <YAxis stroke="#64748b" fontSize={10} fontVariant="mono" />
                <Tooltip
                  contentStyle={{ backgroundColor: "#020617", borderColor: "#1e293b", borderRadius: "6px", fontSize: "11px", fontFamily: "monospace" }}
                />
                <Bar dataKey="value" fill="#38bdf8" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Doctor Specialty Density & Fee Distribution */}
        <div className="bg-slate-900/50 border border-slate-800 rounded-xl p-5">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-xs font-bold uppercase tracking-widest text-slate-400 font-mono">
              Specialty Density & Avg Fee ($)
            </h3>
            <span className="text-[10px] text-slate-500 font-mono">SQLAlchemy Aggregation</span>
          </div>

          <div className="h-60 bg-slate-950 p-3 rounded-lg border border-slate-800/80">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={specialtyUtilizationData} layout="vertical">
                <XAxis type="number" stroke="#64748b" fontSize={10} />
                <YAxis dataKey="specialty" type="category" stroke="#64748b" fontSize={10} width={80} />
                <Tooltip
                  contentStyle={{ backgroundColor: "#020617", borderColor: "#1e293b", borderRadius: "6px", fontSize: "11px", fontFamily: "monospace" }}
                />
                <Bar dataKey="avgFee" fill="#0ea5e9" radius={[0, 4, 4, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>
    </div>
  );
};
