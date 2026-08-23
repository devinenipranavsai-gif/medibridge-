import React, { useState } from "react";
import { Hospital, UserCheck, Search, Bed, Activity, MapPin, ShieldCheck } from "lucide-react";
import { DoctorItem, HospitalItem } from "../types";

export const DirectoryView: React.FC = () => {
  const [activeTab, setActiveTab] = useState<"doctors" | "hospitals">("doctors");
  const [searchTerm, setSearchTerm] = useState("");
  const [selectedSpecialty, setSelectedSpecialty] = useState("ALL");

  const mockDoctors: DoctorItem[] = [
    {
      id: "doc-1",
      name: "Dr. Sarah Jenkins [DEMO DATA]",
      specialty: "CARDIOLOGY",
      city: "Metropolis",
      consultation_fee: 150,
      years_experience: 14,
      verification_status: "VERIFIED",
      is_available: true,
      hospital_name: "City Central General Hospital"
    },
    {
      id: "doc-2",
      name: "Dr. Marcus Vance [DEMO DATA]",
      specialty: "NEUROLOGY",
      city: "Metropolis",
      consultation_fee: 180,
      years_experience: 18,
      verification_status: "VERIFIED",
      is_available: true,
      hospital_name: "St. Jude Memorial Health Center"
    },
    {
      id: "doc-3",
      name: "Dr. Elena Rostova [DEMO DATA]",
      specialty: "DERMATOLOGY",
      city: "Metropolis",
      consultation_fee: 120,
      years_experience: 9,
      verification_status: "VERIFIED",
      is_available: false,
      hospital_name: "City Central General Hospital"
    },
    {
      id: "doc-4",
      name: "Dr. James Patel [DEMO DATA]",
      specialty: "ORTHOPEDICS",
      city: "Gotham",
      consultation_fee: 160,
      years_experience: 12,
      verification_status: "VERIFIED",
      is_available: true,
      hospital_name: "Apex University Trauma Center"
    },
    {
      id: "doc-5",
      name: "Dr. Lisa Chen [DEMO DATA]",
      specialty: "PEDIATRICS",
      city: "Gotham",
      consultation_fee: 110,
      years_experience: 8,
      verification_status: "VERIFIED",
      is_available: true,
      hospital_name: "Apex University Trauma Center"
    }
  ];

  const mockHospitals: HospitalItem[] = [
    {
      id: "hosp-1",
      name: "City Central General Hospital [DEMO DATA]",
      address: "100 Medical Blvd",
      city: "Metropolis",
      phone: "+1-555-0201",
      emergency_helpline: "+1-555-0911",
      total_beds: 150,
      available_beds: 45,
      icu_available_beds: 12,
      bed_status_source: "HL7_INTEGRATION",
      lat: 37.7749,
      lng: -122.4194
    },
    {
      id: "hosp-2",
      name: "St. Jude Memorial Health Center [DEMO DATA]",
      address: "450 Hope Way",
      city: "Metropolis",
      phone: "+1-555-0202",
      emergency_helpline: "+1-555-0912",
      total_beds: 200,
      available_beds: 18,
      icu_available_beds: 4,
      bed_status_source: "MANUAL_FEED",
      lat: 37.7833,
      lng: -122.4167
    },
    {
      id: "hosp-3",
      name: "Apex University Trauma Center [DEMO DATA]",
      address: "789 Campus Drive",
      city: "Gotham",
      phone: "+1-555-0203",
      emergency_helpline: "+1-555-0913",
      total_beds: 320,
      available_beds: 82,
      icu_available_beds: 28,
      bed_status_source: "HL7_INTEGRATION",
      lat: 37.7650,
      lng: -122.4300
    }
  ];

  const specialties = ["ALL", "CARDIOLOGY", "NEUROLOGY", "DERMATOLOGY", "ORTHOPEDICS", "PEDIATRICS"];

  const filteredDoctors = mockDoctors.filter((d) => {
    const matchesSearch = d.name.toLowerCase().includes(searchTerm.toLowerCase()) || d.city.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesSpec = selectedSpecialty === "ALL" || d.specialty === selectedSpecialty;
    return matchesSearch && matchesSpec;
  });

  const filteredHospitals = mockHospitals.filter((h) =>
    h.name.toLowerCase().includes(searchTerm.toLowerCase()) || h.city.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div className="space-y-4">
      {/* Bento Top Header & Summary Strip */}
      <div className="grid grid-cols-1 md:grid-cols-12 gap-4">
        {/* Registry Summary Bento */}
        <div className="md:col-span-8 bg-slate-900/50 border border-slate-800 rounded-xl p-5 flex flex-col justify-between">
          <div>
            <div className="flex items-center justify-between mb-3">
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 rounded-full bg-sky-500"></div>
                <h2 className="text-xs font-bold uppercase tracking-widest text-slate-500">
                  Phase 2: Verified Healthcare Provider Registry
                </h2>
              </div>
              <span className="text-[10px] font-mono text-sky-400 bg-sky-500/10 px-2 py-0.5 border border-sky-500/20 rounded">
                SCHEMA_RBAC_ACTIVE
              </span>
            </div>

            <div className="flex flex-wrap gap-2 mb-4">
              <div className="px-2.5 py-1 bg-sky-500/10 text-sky-400 text-[10px] font-mono border border-sky-500/20 rounded">
                DR_SARAH_JENKINS (VERIFIED)
              </div>
              <div className="px-2.5 py-1 bg-sky-500/10 text-sky-400 text-[10px] font-mono border border-sky-500/20 rounded">
                CITY_CENTRAL_GEN (VERIFIED)
              </div>
              <div className="px-2.5 py-1 bg-sky-500/10 text-sky-400 text-[10px] font-mono border border-sky-500/20 rounded">
                ST_JUDE_HEALTH (VERIFIED)
              </div>
              <div className="px-2.5 py-1 bg-sky-500/10 text-sky-400 text-[10px] font-mono border border-sky-500/20 rounded">
                APEX_TRAUMA_CTR (VERIFIED)
              </div>
            </div>
          </div>

          {/* Controls Bar */}
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pt-3 border-t border-slate-800/80">
            <div className="flex bg-slate-950 p-1 rounded-lg border border-slate-800 w-fit">
              <button
                onClick={() => setActiveTab("doctors")}
                className={`px-3 py-1.5 rounded-md text-xs font-mono font-bold flex items-center space-x-1.5 transition-all ${
                  activeTab === "doctors" ? "bg-sky-500 text-slate-950 shadow" : "text-slate-400 hover:text-white"
                }`}
              >
                <UserCheck className="w-3.5 h-3.5" />
                <span>DOCTORS ({mockDoctors.length})</span>
              </button>
              <button
                onClick={() => setActiveTab("hospitals")}
                className={`px-3 py-1.5 rounded-md text-xs font-mono font-bold flex items-center space-x-1.5 transition-all ${
                  activeTab === "hospitals" ? "bg-sky-500 text-slate-950 shadow" : "text-slate-400 hover:text-white"
                }`}
              >
                <Hospital className="w-3.5 h-3.5" />
                <span>FACILITIES ({mockHospitals.length})</span>
              </button>
            </div>

            <div className="flex items-center space-x-2">
              <div className="relative">
                <Search className="w-3.5 h-3.5 text-slate-500 absolute left-2.5 top-2.5" />
                <input
                  type="text"
                  placeholder="Search name or city..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="bg-slate-950 border border-slate-800 rounded-lg pl-8 pr-3 py-1.5 text-xs text-slate-200 placeholder-slate-500 focus:outline-none focus:border-sky-500 font-mono"
                />
              </div>
              {activeTab === "doctors" && (
                <select
                  value={selectedSpecialty}
                  onChange={(e) => setSelectedSpecialty(e.target.value)}
                  className="bg-slate-950 border border-slate-800 rounded-lg px-2.5 py-1.5 text-xs text-slate-300 focus:outline-none focus:border-sky-500 font-mono"
                >
                  {specialties.map((s) => (
                    <option key={s} value={s}>
                      {s}
                    </option>
                  ))}
                </select>
              )}
            </div>
          </div>
        </div>

        {/* Live Aggregation Bento Card */}
        <div className="md:col-span-4 bg-slate-900/50 border border-slate-800 rounded-xl p-5 flex flex-col justify-between">
          <h2 className="text-xs font-bold uppercase tracking-widest text-slate-500 mb-2">
            Capacity Overview
          </h2>

          <div className="grid grid-cols-2 gap-3">
            <div className="bg-slate-950 p-3 rounded-lg border border-slate-800">
              <p className="text-[10px] font-mono text-slate-500 mb-1">AVAILABLE BEDS</p>
              <p className="text-2xl font-mono text-sky-400 font-bold">145</p>
            </div>
            <div className="bg-slate-950 p-3 rounded-lg border border-slate-800">
              <p className="text-[10px] font-mono text-slate-500 mb-1">ICU CAPACITY</p>
              <p className="text-2xl font-mono text-emerald-400 font-bold">44</p>
            </div>
          </div>

          <div className="mt-3 text-[10px] font-mono text-slate-400 bg-slate-950 p-2 rounded border border-slate-800/80">
            SYNC PROTOCOL: HL7_V2 / FHIR_R4
          </div>
        </div>
      </div>

      {/* Doctor Bento Cards */}
      {activeTab === "doctors" && (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {filteredDoctors.map((doc) => (
            <div key={doc.id} className="bg-slate-900/50 border border-slate-800 rounded-xl p-5 hover:border-slate-700 transition-all flex flex-col justify-between">
              <div>
                <div className="flex items-start justify-between">
                  <div>
                    <h3 className="text-sm font-bold text-white">{doc.name}</h3>
                    <span className="inline-block mt-1 px-2 py-0.5 bg-sky-500/10 text-sky-400 border border-sky-500/20 text-[10px] font-mono font-semibold rounded">
                      {doc.specialty}
                    </span>
                  </div>
                  <span className="flex items-center space-x-1 text-[10px] font-mono px-2 py-0.5 bg-emerald-500/10 text-emerald-300 border border-emerald-500/30 rounded font-semibold">
                    <ShieldCheck className="w-3 h-3 text-emerald-400" />
                    <span>{doc.verification_status}</span>
                  </span>
                </div>

                <div className="mt-4 space-y-1.5 text-xs text-slate-400 font-mono">
                  <div className="flex items-center space-x-2">
                    <Hospital className="w-3.5 h-3.5 text-slate-500" />
                    <span>{doc.hospital_name}</span>
                  </div>
                  <div className="flex items-center space-x-2">
                    <MapPin className="w-3.5 h-3.5 text-slate-500" />
                    <span>{doc.city} ({doc.years_experience} yrs exp)</span>
                  </div>
                </div>
              </div>

              <div className="mt-4 pt-3 border-t border-slate-800/80 flex items-center justify-between">
                <div>
                  <span className="text-[10px] font-mono text-slate-500 uppercase">Consult Fee</span>
                  <p className="text-sm font-bold font-mono text-white">${doc.consultation_fee}</p>
                </div>
                <span
                  className={`text-[10px] font-mono px-2.5 py-1 rounded font-bold uppercase ${
                    doc.is_available ? "bg-emerald-500/20 text-emerald-300 border border-emerald-500/30" : "bg-slate-950 text-slate-500 border border-slate-800"
                  }`}
                >
                  {doc.is_available ? "Available Today" : "Off Duty"}
                </span>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Hospital Bed Availability Cards */}
      {activeTab === "hospitals" && (
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          {filteredHospitals.map((hosp) => {
            const occupancyPct = Math.round(((hosp.total_beds - hosp.available_beds) / hosp.total_beds) * 100);
            return (
              <div key={hosp.id} className="bg-slate-900/50 border border-slate-800 rounded-xl p-5 space-y-4 flex flex-col justify-between">
                <div>
                  <div className="flex items-start justify-between gap-2">
                    <h3 className="text-sm font-bold text-white">{hosp.name}</h3>
                    <span
                      className={`text-[9px] px-2 py-0.5 rounded font-mono font-bold uppercase border ${
                        hosp.bed_status_source === "HL7_INTEGRATION"
                          ? "bg-sky-500/10 text-sky-300 border-sky-500/30"
                          : "bg-amber-500/10 text-amber-300 border-amber-500/30"
                      }`}
                    >
                      {hosp.bed_status_source}
                    </span>
                  </div>
                  <div className="flex items-center space-x-1.5 text-xs text-slate-400 mt-1 font-mono">
                    <MapPin className="w-3.5 h-3.5 text-slate-500" />
                    <span>{hosp.address}, {hosp.city}</span>
                  </div>
                </div>

                {/* Bed Metric Inset Tiles */}
                <div className="grid grid-cols-2 gap-2 bg-slate-950 p-3 rounded-lg border border-slate-800/80">
                  <div>
                    <span className="text-[10px] font-mono text-slate-500 uppercase flex items-center space-x-1">
                      <Bed className="w-3 h-3 text-sky-400" />
                      <span>Available</span>
                    </span>
                    <p className="text-lg font-mono font-bold text-sky-300 mt-0.5">
                      {hosp.available_beds} <span className="text-xs text-slate-600 font-normal">/ {hosp.total_beds}</span>
                    </p>
                  </div>
                  <div>
                    <span className="text-[10px] font-mono text-slate-500 uppercase flex items-center space-x-1">
                      <Activity className="w-3 h-3 text-rose-400" />
                      <span>ICU Open</span>
                    </span>
                    <p className="text-lg font-mono font-bold text-rose-400 mt-0.5">{hosp.icu_available_beds}</p>
                  </div>
                </div>

                {/* Occupancy Progress Bar */}
                <div>
                  <div className="flex justify-between text-xs mb-1 font-mono">
                    <span className="text-slate-500">OCCUPANCY</span>
                    <span className="font-semibold text-slate-200">{occupancyPct}%</span>
                  </div>
                  <div className="w-full bg-slate-950 rounded-full h-1.5 overflow-hidden">
                    <div
                      className={`h-1.5 rounded-full ${occupancyPct > 85 ? "bg-red-500" : "bg-sky-500"}`}
                      style={{ width: `${occupancyPct}%` }}
                    />
                  </div>
                </div>

                <div className="pt-2 border-t border-slate-800/80 flex items-center justify-between text-xs font-mono">
                  <span className="text-slate-500">Emergency:</span>
                  <a href={`tel:${hosp.emergency_helpline}`} className="text-rose-400 font-bold hover:underline">
                    {hosp.emergency_helpline}
                  </a>
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
};
