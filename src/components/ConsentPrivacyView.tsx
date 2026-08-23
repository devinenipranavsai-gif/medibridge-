import React, { useState } from "react";
import { ShieldCheck, ShieldOff } from "lucide-react";
import { ConsentRecord } from "../types";

export const ConsentPrivacyView: React.FC = () => {
  const [consents, setConsents] = useState<ConsentRecord[]>([
    {
      id: "cst-101",
      patient_name: "Johnathan Reed [DEMO DATA]",
      provider_name: "Dr. Sarah Jenkins (Cardiology)",
      purpose: "Cardiovascular evaluation & ECG diagnostic reviews",
      data_scope: "ALL_RECORDS",
      status: "ACTIVE",
      granted_at: "2026-08-01T10:00:00Z",
      expires_at: "2026-11-01T10:00:00Z"
    },
    {
      id: "cst-102",
      patient_name: "Emily Thorne [DEMO DATA]",
      provider_name: "Dr. Marcus Vance (Neurology)",
      purpose: "Neurology second opinion consultation",
      data_scope: "ALL_RECORDS",
      status: "ACTIVE",
      granted_at: "2026-08-10T14:00:00Z",
      expires_at: "2026-10-10T14:00:00Z"
    },
    {
      id: "cst-103",
      patient_name: "Robert Sterling [DEMO DATA]",
      provider_name: "Dr. Elena Rostova (Dermatology)",
      purpose: "Allergy patch testing analysis",
      data_scope: "PRESCRIPTIONS_ONLY",
      status: "REVOKED",
      granted_at: "2026-07-01T09:00:00Z",
      revoked_at: "2026-08-15T12:00:00Z",
      revocation_reason: "Treatment completed; access revoked by patient"
    }
  ]);

  const [testResult, setTestResult] = useState<string | null>(null);

  const handleRevoke = (id: string) => {
    setConsents(
      consents.map((c) =>
        c.id === id
          ? {
              ...c,
              status: "REVOKED",
              revoked_at: new Date().toISOString(),
              revocation_reason: "Patient clicked Instant Revoke button"
            }
          : c
      )
    );
  };

  const testAccessControl = (providerName: string, isConsented: boolean) => {
    if (isConsented) {
      setTestResult(`ACCESS_GRANTED: Provider '${providerName}' holds verified active consent. Returning 200 OK + EHR records. SHA-256 Audit Log appended.`);
    } else {
      setTestResult(`ACCESS_DENIED: Provider '${providerName}' has NO active consent or established clinical relationship. Returning 403 Forbidden. Audit alarm recorded.`);
    }
  };

  const activeCount = consents.filter(c => c.status === "ACTIVE").length;

  return (
    <div className="space-y-4">
      {/* Bento Top Section */}
      <div className="grid grid-cols-1 md:grid-cols-12 gap-4">
        {/* Consent Engine Controls Card */}
        <div className="md:col-span-8 bg-slate-900/50 border border-slate-800 rounded-xl p-5 flex flex-col justify-between">
          <div>
            <div className="flex items-center justify-between mb-3">
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 rounded-full bg-sky-500"></div>
                <h2 className="text-xs font-bold uppercase tracking-widest text-slate-500">
                  Phase 4: HIPAA / GDPR Consent-Gated Access Control
                </h2>
              </div>
              <span className="text-[10px] font-mono text-sky-400 bg-sky-500/10 px-2 py-0.5 border border-sky-500/20 rounded">
                EHR_ZERO_TRUST_ENGINE
              </span>
            </div>

            <p className="text-sm text-slate-300 mb-4">
              Doctors receive zero blanket access. Sensitive EHR records are unlocked exclusively with active granular patient consent or verified clinical encounters.
            </p>

            {/* Test Simulation Controls */}
            <div className="flex flex-wrap gap-2 mb-2">
              <button
                onClick={() => testAccessControl("Dr. Sarah Jenkins (Cardiology)", true)}
                className="px-3.5 py-2 bg-emerald-500/10 hover:bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 rounded-lg text-xs font-mono font-bold flex items-center space-x-2 transition-all cursor-pointer"
              >
                <ShieldCheck className="w-4 h-4 text-emerald-400" />
                <span>QUERY: AUTHORIZED (DR. JENKINS)</span>
              </button>
              <button
                onClick={() => testAccessControl("Dr. Stranger (Unauthorized)", false)}
                className="px-3.5 py-2 bg-rose-500/10 hover:bg-rose-500/20 text-rose-300 border border-rose-500/30 rounded-lg text-xs font-mono font-bold flex items-center space-x-2 transition-all cursor-pointer"
              >
                <ShieldOff className="w-4 h-4 text-rose-400" />
                <span>QUERY: UNAUTHORIZED (TEST 403)</span>
              </button>
            </div>
          </div>

          {/* Test Feedback Banner */}
          {testResult && (
            <div className="mt-4 p-3 rounded-lg bg-slate-950 border border-slate-800 text-xs font-mono text-slate-200">
              <span className="text-sky-400">[POLICY_EVAL]</span> {testResult}
            </div>
          )}
        </div>

        {/* Status Metrics Bento */}
        <div className="md:col-span-4 bg-slate-900/50 border border-slate-800 rounded-xl p-5 flex flex-col justify-between">
          <h2 className="text-xs font-bold uppercase tracking-widest text-slate-500 mb-3">
            Consent Ledger Metrics
          </h2>

          <div className="grid grid-cols-2 gap-3">
            <div className="bg-slate-950 p-3 rounded-lg border border-slate-800 text-center">
              <p className="text-[10px] font-mono text-slate-500 uppercase mb-1">ACTIVE GRANTS</p>
              <p className="text-2xl font-mono text-emerald-400 font-bold">{activeCount}</p>
            </div>
            <div className="bg-slate-950 p-3 rounded-lg border border-slate-800 text-center">
              <p className="text-[10px] font-mono text-slate-500 uppercase mb-1">REVOKED</p>
              <p className="text-2xl font-mono text-rose-400 font-bold">{consents.length - activeCount}</p>
            </div>
          </div>

          <div className="mt-3 text-[10px] font-mono text-slate-400 bg-slate-950 p-2 rounded border border-slate-800/80 text-center">
            IMMUTABLE AUDIT LOG: SHA-256 CHAIN
          </div>
        </div>
      </div>

      {/* Consents Bento Ledger */}
      <div className="bg-slate-900/50 border border-slate-800 rounded-xl overflow-hidden">
        <div className="px-5 py-3.5 border-b border-slate-800 flex items-center justify-between bg-slate-950/40">
          <h3 className="text-xs font-bold uppercase tracking-widest text-slate-400">
            Granular Patient EHR Consent Grants & Revocations
          </h3>
          <span className="text-[10px] font-mono text-slate-500">AUDIT_TRAIL_SYNCED</span>
        </div>

        <div className="divide-y divide-slate-800/80">
          {consents.map((c) => (
            <div key={c.id} className="p-4 flex flex-col md:flex-row md:items-center justify-between gap-4 bg-slate-950/20">
              <div className="space-y-1">
                <div className="flex items-center space-x-2">
                  <span className="text-xs font-mono font-bold text-sky-400">{c.id}</span>
                  <span className="text-sm font-semibold text-white">{c.provider_name}</span>
                  <span
                    className={`text-[9px] font-mono font-bold px-2 py-0.5 rounded uppercase ${
                      c.status === "ACTIVE"
                        ? "bg-emerald-500/20 text-emerald-300 border border-emerald-500/30"
                        : "bg-rose-500/20 text-rose-300 border border-rose-500/30"
                    }`}
                  >
                    {c.status}
                  </span>
                </div>
                <p className="text-xs text-slate-300 font-mono text-[11px]">
                  <span className="text-slate-500">Patient:</span> {c.patient_name} •{" "}
                  <span className="text-slate-500">Scope:</span> <span className="text-sky-300">{c.data_scope}</span>
                </p>
                <p className="text-xs text-slate-400 font-mono text-[11px]">Purpose: {c.purpose}</p>
                {c.revocation_reason && (
                  <p className="text-[11px] text-rose-400 font-mono">Revoked Reason: {c.revocation_reason}</p>
                )}
              </div>

              <div>
                {c.status === "ACTIVE" ? (
                  <button
                    onClick={() => handleRevoke(c.id)}
                    className="px-3 py-1.5 bg-rose-500/10 hover:bg-rose-500/20 text-rose-300 border border-rose-500/30 rounded text-xs font-mono font-bold flex items-center space-x-1.5 transition-all cursor-pointer"
                  >
                    <ShieldOff className="w-3.5 h-3.5" />
                    <span>INSTANT REVOKE</span>
                  </button>
                ) : (
                  <span className="text-[10px] text-slate-500 font-mono bg-slate-950 px-2 py-1 rounded border border-slate-800">
                    ACCESS_LOCKED
                  </span>
                )}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};
