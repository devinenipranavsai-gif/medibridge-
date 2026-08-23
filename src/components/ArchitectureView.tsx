import React from "react";
import { Terminal, CheckCircle2 } from "lucide-react";

export const ArchitectureView: React.FC = () => {
  const backendModules = [
    {
      domain: "Core Infrastructure",
      files: ["app/core/config.py", "app/core/database.py", "app/core/security.py"],
      description: "Pydantic settings with .env validation, SQLAlchemy 2.0 engine/session, passlib/argon2 & python-jose JWT auth with RBAC dependency."
    },
    {
      domain: "SQLAlchemy 2.0 Domain Models",
      files: [
        "app/models/user.py", "app/models/patient.py", "app/models/doctor.py",
        "app/models/hospital.py", "app/models/appointment.py", "app/models/medical_record.py",
        "app/models/consent.py", "app/models/emergency.py", "app/models/laboratory.py",
        "app/models/pharmacy.py", "app/models/therapy.py", "app/models/audit.py"
      ],
      description: "UUID primary keys, foreign key constraints, composite index (doctor_id, scheduled_time), and audit tracking."
    },
    {
      domain: "Service Layer & Concurrency Engine",
      files: [
        "app/services/ai_service.py", "app/services/appointment_service.py",
        "app/services/emergency_service.py", "app/services/gps_service.py",
        "app/services/analytics_service.py", "app/services/notification_service.py"
      ],
      description: "SELECT ... FOR UPDATE row-locking, emergency state-machine, GPS telemetry ingestion, Pandas analytics computation."
    },
    {
      domain: "Alembic Database Migrations",
      files: ["alembic.ini", "alembic/env.py", "alembic/versions/001_initial_schema.py"],
      description: "Fully configured auto-migrator tracking all 14 schema tables and relationships."
    },
    {
      domain: "Automated PyTest Suite",
      files: [
        "tests/conftest.py", "tests/test_auth.py", "tests/test_appointments.py",
        "tests/test_records_consent.py", "tests/test_emergency.py", "tests/test_analytics.py",
        "tests/test_directory.py"
      ],
      description: "Isolated in-memory SQLite test harness validating authentication, RBAC, double-booking prevention, and consent gating."
    }
  ];

  return (
    <div className="space-y-4">
      {/* Top Architecture Bento */}
      <div className="grid grid-cols-1 md:grid-cols-12 gap-4">
        <div className="md:col-span-8 bg-slate-900/50 border border-slate-800 rounded-xl p-5 flex flex-col justify-between">
          <div>
            <div className="flex items-center justify-between mb-3">
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 rounded-full bg-sky-500"></div>
                <h2 className="text-xs font-bold uppercase tracking-widest text-slate-500">
                  Backend Architecture: FastAPI & PostgreSQL Core
                </h2>
              </div>
              <span className="text-[10px] font-mono text-sky-400 bg-sky-500/10 px-2 py-0.5 border border-sky-500/20 rounded">
                SPEC_COMPLIANT_V1
              </span>
            </div>
            <p className="text-sm text-slate-300 mb-4">
              Runnable Python 3.11+ / FastAPI / SQLAlchemy 2.0 / PostgreSQL backend specifications located in <code className="text-sky-400 font-mono">/medibridge_backend</code>.
            </p>
          </div>

          <div className="grid grid-cols-3 gap-2">
            <div className="bg-slate-950 p-2.5 rounded border border-slate-800 text-center font-mono">
              <span className="text-[10px] text-slate-500">PYTHON</span>
              <p className="text-xs font-bold text-white">3.11+</p>
            </div>
            <div className="bg-slate-950 p-2.5 rounded border border-slate-800 text-center font-mono">
              <span className="text-[10px] text-slate-500">ORM</span>
              <p className="text-xs font-bold text-white">SQLAlchemy 2.0</p>
            </div>
            <div className="bg-slate-950 p-2.5 rounded border border-slate-800 text-center font-mono">
              <span className="text-[10px] text-slate-500">ENGINE</span>
              <p className="text-xs font-bold text-white">FastAPI Async</p>
            </div>
          </div>
        </div>

        {/* CLI Quickstart Card */}
        <div className="md:col-span-4 bg-slate-900/50 border border-slate-800 rounded-xl p-5 flex flex-col justify-between">
          <div className="flex items-center space-x-2 text-sky-400 font-mono font-bold text-xs mb-3">
            <Terminal className="w-4 h-4" />
            <span>QUICK START BOOTSTRAP</span>
          </div>

          <div className="bg-slate-950 p-3 rounded-lg border border-slate-800 font-mono text-[11px] text-slate-300 space-y-1.5 overflow-x-auto">
            <p className="text-slate-500"># Start backend server</p>
            <p className="text-sky-300">alembic upgrade head</p>
            <p className="text-sky-300">python scripts/seed_demo_data.py</p>
            <p className="text-emerald-400 font-bold">uvicorn app.main:app --reload</p>
            <p className="text-slate-400">pytest</p>
          </div>

          <div className="mt-2 text-[10px] font-mono text-slate-500 text-center">
            DOCS AT: http://localhost:8000/docs
          </div>
        </div>
      </div>

      {/* Module Overview Bento Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {backendModules.map((mod, i) => (
          <div key={i} className="bg-slate-900/50 border border-slate-800 rounded-xl p-5 space-y-3 flex flex-col justify-between">
            <div>
              <div className="flex items-center space-x-2 text-xs font-mono font-bold text-white">
                <CheckCircle2 className="w-4 h-4 text-sky-400" />
                <span>{mod.domain}</span>
              </div>
              <p className="text-xs text-slate-400 leading-relaxed mt-2">{mod.description}</p>
            </div>

            <div className="pt-2 border-t border-slate-800/80 flex flex-wrap gap-1">
              {mod.files.map((f, fi) => (
                <span key={fi} className="px-1.5 py-0.5 bg-slate-950 border border-slate-800 text-[10px] font-mono text-sky-400/90 rounded">
                  {f.split("/").pop()}
                </span>
              ))}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
