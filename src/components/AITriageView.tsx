import React, { useState } from "react";
import { HeartPulse, AlertTriangle, CheckCircle2, ShieldAlert, Send, Stethoscope, ArrowRight } from "lucide-react";
import { AIChatResponse } from "../types";

export const AITriageView: React.FC = () => {
  const [inputMessage, setInputMessage] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [response, setResponse] = useState<AIChatResponse | null>(null);

  const samplePrompts = [
    { text: "Severe crushing chest pain radiating to left arm with shortness of breath", isEmergency: true },
    { text: "Itchy red rash and dry eczema patch on neck for 3 days", isEmergency: false },
    { text: "Frequent throbbing one-sided headaches with nausea and light sensitivity", isEmergency: false },
    { text: "Child has a mild fever of 100.4 F and runny nose for 24 hours", isEmergency: false }
  ];

  const handleTriage = async (textToSend?: string) => {
    const text = textToSend || inputMessage;
    if (!text.trim()) return;

    setIsLoading(true);
    try {
      const res = await fetch("/api/ai/triage", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text }),
      });
      const data = await res.json();
      setResponse(data);
    } catch (err) {
      console.error(err);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="space-y-4">
      {/* Bento Grid Header Tile */}
      <div className="grid grid-cols-1 md:grid-cols-12 gap-4">
        {/* Main Input Bento Card */}
        <div className="md:col-span-8 bg-slate-900/50 border border-slate-800 rounded-xl p-5 flex flex-col justify-between">
          <div>
            <div className="flex items-center justify-between mb-3">
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 rounded-full bg-sky-500"></div>
                <h2 className="text-xs font-bold uppercase tracking-widest text-slate-500">
                  Phase 7: AI Clinical Symptom Triage
                </h2>
              </div>
              <span className="text-[10px] font-mono text-sky-400 bg-sky-500/10 px-2 py-0.5 border border-sky-500/20 rounded">
                PROVIDER_AGNOSTIC_EVAL
              </span>
            </div>

            <p className="text-sm text-slate-300 mb-4">
              Enter patient symptoms for immediate clinical acuity assessment, specialty routing, and red-flag emergency detection.
            </p>

            {/* Quick scenarios */}
            <div className="mb-4">
              <p className="text-[10px] font-mono text-slate-500 uppercase mb-2">QUICK BENCHMARK SCENARIOS:</p>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                {samplePrompts.map((item, idx) => (
                  <button
                    key={idx}
                    onClick={() => {
                      setInputMessage(item.text);
                      handleTriage(item.text);
                    }}
                    className="text-left text-xs p-2.5 rounded-lg bg-slate-950 hover:bg-slate-900 border border-slate-800 text-slate-300 hover:text-white transition-all group"
                  >
                    <div className="flex items-center justify-between mb-1">
                      <span className={`text-[9px] font-mono px-1.5 py-0.5 rounded font-bold uppercase ${
                        item.isEmergency ? "bg-red-500/20 text-red-400 border border-red-500/30" : "bg-slate-800 text-slate-400"
                      }`}>
                        {item.isEmergency ? "Emergency Trigger" : "Standard Triage"}
                      </span>
                      <ArrowRight className="w-3 h-3 text-slate-600 group-hover:text-sky-400 transition-colors" />
                    </div>
                    <span className="line-clamp-1">{item.text}</span>
                  </button>
                ))}
              </div>
            </div>
          </div>

          {/* Input & Evaluation Box */}
          <div className="flex gap-2 pt-2 border-t border-slate-800/80">
            <textarea
              value={inputMessage}
              onChange={(e) => setInputMessage(e.target.value)}
              placeholder="Describe symptoms (e.g. onset, pain location, radiation, vitals)..."
              rows={2}
              className="flex-1 bg-slate-950 border border-slate-800 rounded-lg p-3 text-xs text-slate-100 placeholder-slate-500 focus:outline-none focus:border-sky-500 focus:ring-1 focus:ring-sky-500 resize-none font-mono"
            />
            <button
              onClick={() => handleTriage()}
              disabled={isLoading || !inputMessage.trim()}
              className="px-5 bg-sky-500 hover:bg-sky-400 disabled:opacity-50 text-slate-950 font-bold rounded-lg text-xs flex items-center justify-center space-x-2 transition-all cursor-pointer shadow"
            >
              {isLoading ? (
                <div className="w-4 h-4 border-2 border-slate-950 border-t-transparent rounded-full animate-spin" />
              ) : (
                <>
                  <Send className="w-3.5 h-3.5" />
                  <span className="hidden sm:inline">EVALUATE</span>
                </>
              )}
            </button>
          </div>
        </div>

        {/* Bento AI Status & Protocol Pill Card */}
        <div className="md:col-span-4 bg-sky-500 border border-sky-400 rounded-xl p-5 text-slate-950 flex flex-col justify-between shadow-sm">
          <div>
            <div className="flex items-center justify-between mb-1">
              <h2 className="text-xs font-black uppercase tracking-widest opacity-75">Clinical Protocol</h2>
              <span className="text-[10px] font-mono font-bold bg-slate-950 text-sky-400 px-2 py-0.5 rounded">
                SAFETY_LAYER_V2
              </span>
            </div>
            <p className="text-lg font-bold leading-snug mt-2">
              Automated Acuity Triage & Doctor Specialty Routing
            </p>
            <p className="text-xs font-medium opacity-85 mt-2 leading-relaxed">
              Maps unformatted complaints directly into structured clinical departments, alerting emergency services instantly for acute conditions.
            </p>
          </div>

          <div className="pt-4 border-t border-slate-950/20 flex justify-between items-end">
            <p className="text-[10px] font-bold opacity-75 max-w-[200px] italic leading-tight">
              DISCLAIMER: AI NEVER DIAGNOSES OR PRESCRIBES. COORDINATION ONLY.
            </p>
            <HeartPulse className="w-7 h-7 opacity-80" />
          </div>
        </div>
      </div>

      {/* Response Display */}
      {response && (
        <div className="space-y-4">
          {response.emergency_flag ? (
            <div className="bg-red-950/20 border border-red-900/60 rounded-xl p-5 text-red-200">
              <div className="flex items-start gap-4">
                <div className="w-2 h-14 bg-red-500 rounded-full flex-shrink-0"></div>
                <div className="flex-grow">
                  <div className="flex justify-between items-center mb-1">
                    <span className="text-xs font-bold font-mono text-red-400 uppercase tracking-wide">
                      CRITICAL EMERGENCY ACUITY DETECTED
                    </span>
                    <span className="text-[10px] font-mono text-red-400 bg-red-500/20 px-2 py-0.5 rounded font-bold">
                      RED_FLAG_ACTIVE
                    </span>
                  </div>
                  <p className="mt-1 text-sm text-red-100 font-medium">
                    {response.guidance}
                  </p>
                  <div className="mt-4 flex flex-wrap gap-2">
                    <button className="px-4 py-2 bg-red-600 hover:bg-red-500 text-white font-bold text-xs rounded-lg shadow flex items-center space-x-2 transition-colors">
                      <ShieldAlert className="w-4 h-4" />
                      <span>Instant MediBridge Ambulance Dispatch</span>
                    </button>
                    <a href="tel:911" className="px-4 py-2 bg-slate-950 hover:bg-slate-900 text-red-300 border border-red-500/40 text-xs font-bold rounded-lg flex items-center space-x-1">
                      <span>Call Emergency (911 / 112)</span>
                    </a>
                  </div>
                </div>
              </div>
            </div>
          ) : (
            <div className="bg-slate-900/50 border border-slate-800 rounded-xl p-5">
              <div className="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-3 mb-4">
                <div className="flex items-center space-x-3">
                  <Stethoscope className="w-5 h-5 text-sky-400" />
                  <span className="text-xs font-bold uppercase tracking-wider text-slate-400">Recommended Specialty:</span>
                  <span className="px-2.5 py-0.5 bg-sky-500/10 text-sky-400 font-mono text-xs font-bold rounded border border-sky-500/20">
                    {response.suggested_specialty}
                  </span>
                </div>
                <span className="text-[10px] font-mono px-2 py-0.5 bg-slate-950 text-slate-400 border border-slate-800 rounded">
                  INTENT: {response.intent}
                </span>
              </div>

              <div className="text-xs text-slate-200 leading-relaxed mb-4 p-3 bg-slate-950 rounded-lg border border-slate-800 font-mono">
                {response.guidance}
              </div>

              <div>
                <h4 className="text-[10px] font-bold uppercase tracking-widest text-slate-500 mb-2 font-mono">
                  ACTION PROTOCOL CHECKLIST:
                </h4>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                  {response.recommended_actions.map((act, i) => (
                    <div key={i} className="flex items-center space-x-2 text-xs text-slate-300 p-2.5 bg-slate-950 rounded-lg border border-slate-800/80">
                      <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400 flex-shrink-0" />
                      <span>{act}</span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          )}

          {/* Mandatory Medical Disclaimer Banner */}
          <div className="bg-slate-950 border border-amber-500/20 rounded-xl p-3.5 flex items-start space-x-3 text-amber-300/80 text-xs">
            <AlertTriangle className="w-4 h-4 text-amber-400 flex-shrink-0 mt-0.5" />
            <div>
              <span className="font-mono font-bold text-amber-300 uppercase text-[10px] tracking-wider block mb-0.5">
                MANDATORY CLINICAL SAFETY DISCLAIMER
              </span>
              <span className="text-slate-400 text-xs">{response.disclaimer}</span>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
