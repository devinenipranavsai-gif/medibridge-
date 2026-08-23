import React, { useState, useEffect } from "react";
import { ShieldAlert, Navigation, Radio, Hospital } from "lucide-react";
import { EmergencyDispatch } from "../types";

export const EmergencyTrackerView: React.FC = () => {
  const [dispatch, setDispatch] = useState<EmergencyDispatch>({
    id: "EM-2026-9011",
    caller_name: "Alice Smith [DEMO DATA]",
    pickup_address: "120 Market Street, Metropolis",
    chief_complaint: "Acute crushing chest discomfort and lightheadedness [DEMO DATA]",
    severity_level: "CRITICAL",
    state: "EN_ROUTE",
    ambulance_number: "MED-AMB-01 (ALS Advanced)",
    hospital_name: "City Central General Hospital",
    current_lat: 37.7765,
    current_lng: -122.4185,
    speed: 56.4,
    heading: 94.2
  });

  const stateMachineSequence: EmergencyDispatch["state"][] = [
    "CREATED",
    "SEARCHING",
    "HOSPITAL_SELECTED",
    "AMBULANCE_ASSIGNED",
    "EN_ROUTE",
    "ARRIVED",
    "PATIENT_PICKED_UP",
    "AT_HOSPITAL",
    "COMPLETED"
  ];

  // Simulated GPS Telemetry heartbeat
  useEffect(() => {
    const interval = setInterval(() => {
      setDispatch((prev) => ({
        ...prev,
        current_lat: Number((prev.current_lat + (Math.random() - 0.48) * 0.0008).toFixed(6)),
        current_lng: Number((prev.current_lng + (Math.random() - 0.48) * 0.0008).toFixed(6)),
        speed: Number((48 + Math.random() * 14).toFixed(1)),
        heading: Number(((prev.heading + (Math.random() - 0.5) * 5 + 360) % 360).toFixed(1))
      }));
    }, 2000);
    return () => clearInterval(interval);
  }, []);

  const handleStepState = (nextState: EmergencyDispatch["state"]) => {
    setDispatch((prev) => ({ ...prev, state: nextState }));
  };

  const currentIndex = stateMachineSequence.indexOf(dispatch.state);

  return (
    <div className="space-y-4">
      {/* Bento Emergency Top Summary */}
      <div className="grid grid-cols-1 md:grid-cols-12 gap-4">
        {/* Active Incident Bento */}
        <div className="md:col-span-8 bg-slate-900/50 border border-slate-800 rounded-xl p-5 flex flex-col justify-between">
          <div>
            <div className="flex items-center justify-between mb-3">
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 rounded-full bg-rose-500 animate-ping"></div>
                <h2 className="text-xs font-bold uppercase tracking-widest text-slate-500">
                  Phase 5: Emergency Haversine Dispatch & GPS Telemetry
                </h2>
              </div>
              <div className="flex items-center space-x-2 bg-slate-950 px-2 py-1 rounded border border-slate-800">
                <Radio className="w-3.5 h-3.5 text-emerald-400 animate-pulse" />
                <span className="text-[10px] font-mono text-emerald-400">TELEMETRY_STREAM_LIVE</span>
              </div>
            </div>

            <div className="flex items-start justify-between gap-4 mb-4">
              <div>
                <div className="flex items-center space-x-2">
                  <span className="text-lg font-bold font-mono text-white">{dispatch.id}</span>
                  <span className="px-2 py-0.5 bg-rose-500/20 text-rose-300 border border-rose-500/30 text-[10px] font-bold font-mono rounded">
                    {dispatch.severity_level}
                  </span>
                </div>
                <p className="text-xs text-slate-400 mt-1 font-mono">
                  Caller: {dispatch.caller_name} • {dispatch.pickup_address}
                </p>
              </div>
            </div>

            {/* State Machine Visualizer */}
            <div>
              <h4 className="text-[10px] font-bold font-mono text-slate-500 uppercase tracking-wider mb-2">
                STATE MACHINE TRANSITION PIPELINE (CLICK TO STEP)
              </h4>
              <div className="grid grid-cols-3 sm:grid-cols-5 lg:grid-cols-9 gap-1.5">
                {stateMachineSequence.map((st, idx) => {
                  const isPast = idx < currentIndex;
                  const isCurrent = idx === currentIndex;
                  return (
                    <button
                      key={st}
                      onClick={() => handleStepState(st)}
                      className={`p-1.5 rounded text-center text-[9px] font-mono font-bold transition-all cursor-pointer ${
                        isCurrent
                          ? "bg-sky-500 text-slate-950 ring-2 ring-sky-400 shadow-md font-extrabold"
                          : isPast
                          ? "bg-sky-500/10 text-sky-300 border border-sky-500/30"
                          : "bg-slate-950 text-slate-500 border border-slate-800 hover:text-slate-300"
                      }`}
                    >
                      {st.replace("_", " ")}
                    </button>
                  );
                })}
              </div>
            </div>
          </div>
        </div>

        {/* Live Metrics Bento Card */}
        <div className="md:col-span-4 bg-slate-900/50 border border-slate-800 rounded-xl p-5 flex flex-col justify-between">
          <h2 className="text-xs font-bold uppercase tracking-widest text-slate-500 mb-3">
            Haversine Proximity ETA
          </h2>

          <div className="text-center py-3 bg-slate-950 rounded-lg border border-slate-800">
            <div className="text-3xl font-mono text-sky-400 font-bold mb-0.5">6.5 MIN</div>
            <p className="text-[10px] font-mono text-slate-500 uppercase tracking-wider">Estimated Time to Trauma Center</p>
          </div>

          <div className="mt-3 text-[10px] font-mono text-rose-400 bg-rose-500/5 p-2 rounded border border-rose-500/20 text-center">
            HAVERSINE ALGORITHM: OPTIMAL FACILITY LOCKED
          </div>
        </div>
      </div>

      {/* Telemetry and Receiving Facility Bento Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        {/* Real-time Telemetry Coordinates */}
        <div className="bg-slate-900/50 border border-slate-800 rounded-xl p-5 space-y-3">
          <div className="flex items-center space-x-2 text-white text-xs font-bold font-mono uppercase">
            <Navigation className="w-4 h-4 text-sky-400" />
            <span>Assigned Ambulance Telemetry</span>
          </div>

          <div className="space-y-2 text-xs font-mono">
            <div className="flex justify-between p-2.5 bg-slate-950 rounded-lg border border-slate-800/80">
              <span className="text-slate-500">UNIT ID</span>
              <span className="font-bold text-sky-300">{dispatch.ambulance_number}</span>
            </div>
            <div className="flex justify-between p-2.5 bg-slate-950 rounded-lg border border-slate-800/80">
              <span className="text-slate-500">COORDINATES</span>
              <span className="text-slate-200">{dispatch.current_lat}, {dispatch.current_lng}</span>
            </div>
            <div className="flex justify-between p-2.5 bg-slate-950 rounded-lg border border-slate-800/80">
              <span className="text-slate-500">GROUND SPEED</span>
              <span className="font-bold text-amber-300">{dispatch.speed} km/h</span>
            </div>
            <div className="flex justify-between p-2.5 bg-slate-950 rounded-lg border border-slate-800/80">
              <span className="text-slate-500">BEARING</span>
              <span className="text-slate-200">{dispatch.heading}° (E-SE)</span>
            </div>
          </div>
        </div>

        {/* Receiving Emergency Facility */}
        <div className="lg:col-span-2 bg-slate-900/50 border border-slate-800 rounded-xl p-5 space-y-3 flex flex-col justify-between">
          <div className="flex items-center space-x-2 text-white text-xs font-bold font-mono uppercase">
            <Hospital className="w-4 h-4 text-rose-400" />
            <span>Receiving Hospital Facility & Bed Reservation</span>
          </div>

          <div className="bg-slate-950 p-4 rounded-xl border border-slate-800/80 space-y-3">
            <div className="flex items-start justify-between">
              <div>
                <h4 className="text-sm font-bold text-white">{dispatch.hospital_name}</h4>
                <p className="text-xs text-slate-400 mt-0.5 font-mono">100 Medical Blvd, Metropolis</p>
              </div>
              <span className="px-2.5 py-1 bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 text-[10px] font-mono font-bold rounded">
                ICU TRAUMA BED RESERVED
              </span>
            </div>

            <div className="grid grid-cols-2 gap-3 pt-2 text-xs">
              <div className="p-3 bg-slate-900/80 rounded-lg border border-slate-800 font-mono">
                <span className="text-slate-500 text-[10px]">CHIEF COMPLAINT</span>
                <p className="font-medium text-slate-200 mt-1 text-xs">{dispatch.chief_complaint}</p>
              </div>
              <div className="p-3 bg-slate-900/80 rounded-lg border border-slate-800 font-mono">
                <span className="text-slate-500 text-[10px]">CURRENT PHASE STATE</span>
                <p className="text-sm font-bold text-sky-400 mt-1">{dispatch.state}</p>
              </div>
            </div>
          </div>

          <div className="text-[10px] font-mono text-slate-500 flex justify-between">
            <span>SOCKET CHANNEL: /ws/ambulance/EM-2026-9011</span>
            <span>PING: 24ms</span>
          </div>
        </div>
      </div>
    </div>
  );
};
