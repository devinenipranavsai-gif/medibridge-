import React, { useState } from "react";
import { Lock, Clock, CheckCircle2, XCircle, AlertCircle } from "lucide-react";
import { AppointmentRecord } from "../types";

export const AppointmentSimulator: React.FC = () => {
  const [appointments, setAppointments] = useState<AppointmentRecord[]>([
    {
      id: "appt-01",
      patient_name: "Johnathan Reed [DEMO]",
      doctor_name: "Dr. Sarah Jenkins (Cardiology)",
      doctor_id: "doc-1",
      scheduled_time: "2026-08-25T10:00:00Z",
      status: "SCHEDULED",
      reason: "Cardiology follow-up",
      created_at: "2026-08-23T08:00:00Z"
    },
    {
      id: "appt-02",
      patient_name: "Emily Thorne [DEMO]",
      doctor_name: "Dr. Marcus Vance (Neurology)",
      doctor_id: "doc-2",
      scheduled_time: "2026-08-25T11:00:00Z",
      status: "CHECKED_IN",
      reason: "Migraine assessment",
      created_at: "2026-08-23T08:15:00Z"
    },
    {
      id: "appt-03",
      patient_name: "Robert Sterling [DEMO]",
      doctor_name: "Dr. Elena Rostova (Dermatology)",
      doctor_id: "doc-3",
      scheduled_time: "2026-08-24T09:30:00Z",
      status: "MISSED",
      reason: "Skin biopsy review",
      created_at: "2026-08-22T08:00:00Z"
    }
  ]);

  const [bookingFeedback, setBookingFeedback] = useState<{ type: "success" | "conflict"; message: string } | null>(null);

  const simulateDoubleBookingAttempt = (doctorId: string, targetTime: string) => {
    const conflict = appointments.find(
      (a) => a.doctor_id === doctorId && a.scheduled_time === targetTime && !["CANCELLED", "MISSED"].includes(a.status)
    );

    if (conflict) {
      setBookingFeedback({
        type: "conflict",
        message: `HTTP 409 Conflict: Row-level lock detected active appointment (${conflict.id}) for Dr. Sarah Jenkins at ${targetTime}. Double-booking prevented.`
      });
    } else {
      const newAppt: AppointmentRecord = {
        id: `appt-${Date.now().toString().slice(-4)}`,
        patient_name: "New Online Patient [DEMO]",
        doctor_name: "Dr. Sarah Jenkins (Cardiology)",
        doctor_id: doctorId,
        scheduled_time: targetTime,
        status: "SCHEDULED",
        reason: "Routine clinical consultation",
        created_at: new Date().toISOString()
      };
      setAppointments([newAppt, ...appointments]);
      setBookingFeedback({
        type: "success",
        message: `HTTP 201 Created: Transaction locked row successfully and booked appointment ${newAppt.id} at ${targetTime}.`
      });
    }
  };

  const handleStatusTransition = (id: string, newStatus: AppointmentRecord["status"]) => {
    setAppointments(
      appointments.map((a) => (a.id === id ? { ...a, status: newStatus } : a))
    );
  };

  const activeLocks = appointments.filter(a => ["SCHEDULED", "CHECKED_IN"].includes(a.status)).length;

  return (
    <div className="space-y-4">
      {/* Bento Grid Top Section */}
      <div className="grid grid-cols-1 md:grid-cols-12 gap-4">
        {/* Main Controls Card */}
        <div className="md:col-span-8 bg-slate-900/50 border border-slate-800 rounded-xl p-5 flex flex-col justify-between">
          <div>
            <div className="flex items-center justify-between mb-3">
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 rounded-full bg-sky-500"></div>
                <h2 className="text-xs font-bold uppercase tracking-widest text-slate-500">
                  Phase 3: DB Transactions & Concurrency Engine
                </h2>
              </div>
              <span className="text-[10px] font-mono text-emerald-400 bg-emerald-500/10 px-2 py-0.5 border border-emerald-500/20 rounded">
                ROW_LEVEL_LOCKS_ACTIVE
              </span>
            </div>

            <p className="text-sm text-slate-300 mb-4">
              Executes <code className="text-sky-400 font-mono">SELECT ... FOR UPDATE</code> on provider calendar slots to guarantee zero double bookings and enforce transition lifecycle constraints.
            </p>

            {/* Simulation Action Bar */}
            <div className="flex flex-wrap gap-2 mb-2">
              <button
                onClick={() => simulateDoubleBookingAttempt("doc-1", "2026-08-25T10:00:00Z")}
                className="px-3.5 py-2 bg-rose-500/10 hover:bg-rose-500/20 text-rose-300 border border-rose-500/30 rounded-lg text-xs font-mono font-bold flex items-center space-x-2 transition-all cursor-pointer"
              >
                <AlertCircle className="w-4 h-4 text-rose-400" />
                <span>RACE TEST: DOUBLE-BOOK (AUG 25 10:00)</span>
              </button>
              <button
                onClick={() => simulateDoubleBookingAttempt("doc-1", "2026-08-25T14:30:00Z")}
                className="px-3.5 py-2 bg-sky-500 hover:bg-sky-400 text-slate-950 rounded-lg text-xs font-mono font-bold flex items-center space-x-2 transition-all cursor-pointer shadow"
              >
                <CheckCircle2 className="w-4 h-4" />
                <span>BOOK FREE SLOT (AUG 25 14:30)</span>
              </button>
            </div>
          </div>

          {/* Feedback banner */}
          {bookingFeedback && (
            <div
              className={`mt-4 p-3 rounded-lg border text-xs font-mono flex items-start space-x-2 ${
                bookingFeedback.type === "conflict"
                  ? "bg-rose-950/40 border-rose-500/50 text-rose-200"
                  : "bg-emerald-950/40 border-emerald-500/50 text-emerald-200"
              }`}
            >
              {bookingFeedback.type === "conflict" ? (
                <XCircle className="w-4 h-4 text-rose-400 flex-shrink-0 mt-0.5" />
              ) : (
                <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0 mt-0.5" />
              )}
              <span>{bookingFeedback.message}</span>
            </div>
          )}
        </div>

        {/* Status Lock Tile */}
        <div className="md:col-span-4 bg-slate-900/50 border border-slate-800 rounded-xl p-5 flex flex-col justify-between">
          <h2 className="text-xs font-bold uppercase tracking-widest text-slate-500 mb-3">
            Active Transactions
          </h2>

          <div className="text-center py-4 bg-slate-950 rounded-lg border border-slate-800">
            <div className="text-3xl font-mono text-sky-400 font-bold mb-1">{activeLocks}</div>
            <p className="text-[10px] font-mono text-slate-500 uppercase tracking-wider">Active Row Locks (Holding)</p>
          </div>

          <div className="mt-3 text-[10px] font-mono text-emerald-400 bg-emerald-500/5 p-2 rounded border border-emerald-500/20 text-center">
            PREVENTING DOUBLE-BOOKING: ACTIVE
          </div>
        </div>
      </div>

      {/* Appointments Bento Ledger */}
      <div className="bg-slate-900/50 border border-slate-800 rounded-xl overflow-hidden">
        <div className="px-5 py-3.5 border-b border-slate-800 flex items-center justify-between bg-slate-950/40">
          <div className="flex items-center space-x-2">
            <Lock className="w-4 h-4 text-sky-400" />
            <h3 className="text-xs font-bold uppercase tracking-widest text-slate-400">
              Live Database Slot Ledger
            </h3>
          </div>
          <span className="text-[10px] font-mono text-slate-500">{appointments.length} RECORDS IN BUFFER</span>
        </div>

        <div className="divide-y divide-slate-800/80">
          {appointments.map((appt) => (
            <div key={appt.id} className="p-4 flex flex-col md:flex-row md:items-center justify-between gap-4 bg-slate-950/20">
              <div className="space-y-1">
                <div className="flex items-center space-x-2">
                  <span className="text-xs font-mono font-bold text-sky-400">{appt.id}</span>
                  <span className="text-sm font-semibold text-white">{appt.patient_name}</span>
                  <span
                    className={`text-[9px] font-mono font-bold px-2 py-0.5 rounded uppercase ${
                      appt.status === "SCHEDULED"
                        ? "bg-sky-500/20 text-sky-300 border border-sky-500/30"
                        : appt.status === "CHECKED_IN"
                        ? "bg-emerald-500/20 text-emerald-300 border border-emerald-500/30"
                        : appt.status === "MISSED"
                        ? "bg-amber-500/20 text-amber-300 border border-amber-500/30"
                        : "bg-rose-500/20 text-rose-300 border border-rose-500/30"
                    }`}
                  >
                    {appt.status}
                  </span>
                </div>
                <div className="text-xs text-slate-400 flex items-center space-x-3 font-mono">
                  <span>{appt.doctor_name}</span>
                  <span>•</span>
                  <span className="flex items-center space-x-1 text-slate-300">
                    <Clock className="w-3.5 h-3.5 text-sky-400" />
                    <span>{appt.scheduled_time}</span>
                  </span>
                </div>
                <p className="text-xs text-slate-500 font-mono text-[11px]">Reason: {appt.reason}</p>
              </div>

              {/* State Transitions */}
              <div className="flex items-center space-x-2">
                {appt.status === "SCHEDULED" && (
                  <>
                    <button
                      onClick={() => handleStatusTransition(appt.id, "CHECKED_IN")}
                      className="px-2.5 py-1 bg-emerald-500/10 hover:bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 rounded text-xs font-mono font-bold transition-all cursor-pointer"
                    >
                      Check-In
                    </button>
                    <button
                      onClick={() => handleStatusTransition(appt.id, "MISSED")}
                      className="px-2.5 py-1 bg-amber-500/10 hover:bg-amber-500/20 text-amber-300 border border-amber-500/30 rounded text-xs font-mono font-bold transition-all cursor-pointer"
                    >
                      No-Show
                    </button>
                    <button
                      onClick={() => handleStatusTransition(appt.id, "CANCELLED")}
                      className="px-2.5 py-1 bg-rose-500/10 hover:bg-rose-500/20 text-rose-300 border border-rose-500/30 rounded text-xs font-mono font-bold transition-all cursor-pointer"
                    >
                      Cancel
                    </button>
                  </>
                )}
                {appt.status === "CHECKED_IN" && (
                  <button
                    onClick={() => handleStatusTransition(appt.id, "COMPLETED")}
                    className="px-3 py-1.5 bg-sky-500 text-slate-950 rounded text-xs font-mono font-bold transition-all cursor-pointer shadow"
                  >
                    Complete Visit
                  </button>
                )}
                {["MISSED", "CANCELLED", "COMPLETED"].includes(appt.status) && (
                  <span className="text-[10px] text-slate-500 font-mono bg-slate-950 px-2 py-1 rounded border border-slate-800">
                    SLOT_RELEASED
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
