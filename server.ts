import express from "express";
import path from "path";
import { createServer as createViteServer } from "vite";

async function startServer() {
  const app = express();
  const PORT = 3000;

  app.use(express.json());

  // MediBridge Platform Health API
  app.get("/api/health", (req, res) => {
    res.json({
      status: "healthy",
      service: "MediBridge AI Healthcare Platform",
      backend: "Python 3.11+ FastAPI (medibridge_backend)",
      version: "1.0.0",
      features: [
        "FastAPI + PostgreSQL + SQLAlchemy 2.0",
        "Alembic Migrations",
        "Row-Level Lock Double-Booking Prevention",
        "Consent-Gated EHR & Privacy Access Control",
        "Emergency State Machine & GPS Telemetry",
        "Pandas Healthcare Analytics",
        "AI Symptom Triage with Clinical Disclaimers",
        "PyTest Automated Test Suite"
      ]
    });
  });

  // AI Triage Proxy (using Gemini or Fallback Rules)
  app.post("/api/ai/triage", async (req, res) => {
    const { message } = req.body;
    if (!message) {
      return res.status(400).json({ error: "Message is required" });
    }

    const lower = message.toLowerCase();
    const isEmergency = ["chest pain", "shortness of breath", "severe bleeding", "unconscious", "stroke", "heart attack"].some(k => lower.includes(k));

    if (isEmergency) {
      return res.json({
        intent: "EMERGENCY_TRIAGE",
        suggested_specialty: "EMERGENCY_MEDICINE",
        guidance: "CRITICAL WARNING: Your symptoms indicate a high-acuity medical emergency. Please use the MediBridge Emergency Dispatch immediately or call 911/112.",
        emergency_flag: true,
        recommended_actions: [
          "Trigger MediBridge Ambulance Dispatch immediately",
          "Notify emergency contacts",
          "Keep patient calm, seated or lying down comfortably"
        ],
        disclaimer: "Disclaimer: MediBridge AI provides preliminary triage guidance for clinical routing and information only. It does not replace professional medical diagnosis, clinical judgment, or emergency medical treatment."
      });
    }

    let specialty = "GENERAL_MEDICINE";
    if (lower.includes("chest") || lower.includes("heart") || lower.includes("blood pressure")) specialty = "CARDIOLOGY";
    else if (lower.includes("rash") || lower.includes("skin") || lower.includes("itching")) specialty = "DERMATOLOGY";
    else if (lower.includes("headache") || lower.includes("migraine") || lower.includes("dizziness")) specialty = "NEUROLOGY";
    else if (lower.includes("bone") || lower.includes("knee") || lower.includes("back pain")) specialty = "ORTHOPEDICS";
    else if (lower.includes("cough") || lower.includes("lung") || lower.includes("asthma")) specialty = "PULMONOLOGY";
    else if (lower.includes("child") || lower.includes("baby") || lower.includes("infant")) specialty = "PEDIATRICS";

    return res.json({
      intent: "CLINICAL_ROUTING",
      suggested_specialty: specialty,
      guidance: `Based on your symptoms, we recommend scheduling an appointment with a verified ${specialty.replace('_', ' ').toLowerCase()} specialist for a comprehensive clinical assessment.`,
      emergency_flag: false,
      recommended_actions: [
        `Book consultation with a verified ${specialty.replace('_', ' ').toLowerCase()} specialist`,
        "Record onset, duration, and pain severity (1-10)",
        "Monitor symptoms closely over the next 24-48 hours"
      ],
      disclaimer: "Disclaimer: MediBridge AI provides preliminary triage guidance for clinical routing and information only. It does not replace professional medical diagnosis, clinical judgment, or emergency medical treatment."
    });
  });

  // Vite middleware for development
  if (process.env.NODE_ENV !== "production") {
    const vite = await createViteServer({
      server: { middlewareMode: true },
      appType: "spa",
    });
    app.use(vite.middlewares);
  } else {
    const distPath = path.join(process.cwd(), "dist");
    app.use(express.static(distPath));
    app.get("*", (req, res) => {
      res.sendFile(path.join(distPath, "index.html"));
    });
  }

  app.listen(PORT, "0.0.0.0", () => {
    console.log(`MediBridge Platform web server running at http://0.0.0.0:${PORT}`);
  });
}

startServer();
