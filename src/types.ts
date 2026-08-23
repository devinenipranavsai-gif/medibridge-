export interface AIChatResponse {
  intent: string;
  suggested_specialty: string;
  guidance: string;
  emergency_flag: boolean;
  recommended_actions: string[];
  disclaimer: string;
}

export interface DoctorItem {
  id: string;
  name: string;
  specialty: string;
  city: string;
  consultation_fee: number;
  years_experience: number;
  verification_status: string;
  is_available: boolean;
  hospital_name?: string;
}

export interface HospitalItem {
  id: string;
  name: string;
  address: string;
  city: string;
  phone: string;
  emergency_helpline: string;
  total_beds: number;
  available_beds: number;
  icu_available_beds: number;
  bed_status_source: "HL7_INTEGRATION" | "MANUAL_FEED" | "UNKNOWN";
  lat: number;
  lng: number;
}

export interface AppointmentRecord {
  id: string;
  patient_name: string;
  doctor_name: string;
  doctor_id: string;
  scheduled_time: string;
  status: "SCHEDULED" | "CONFIRMED" | "CHECKED_IN" | "IN_PROGRESS" | "COMPLETED" | "CANCELLED" | "MISSED";
  reason: string;
  created_at: string;
}

export interface ConsentRecord {
  id: string;
  patient_name: string;
  provider_name: string;
  purpose: string;
  data_scope: string;
  status: "ACTIVE" | "EXPIRED" | "REVOKED";
  granted_at: string;
  expires_at?: string;
  revoked_at?: string;
  revocation_reason?: string;
}

export interface EmergencyDispatch {
  id: string;
  caller_name: string;
  pickup_address: string;
  chief_complaint: string;
  severity_level: "CRITICAL" | "HIGH" | "MEDIUM" | "LOW";
  state: "CREATED" | "SEARCHING" | "HOSPITAL_SELECTED" | "AMBULANCE_ASSIGNED" | "EN_ROUTE" | "ARRIVED" | "PATIENT_PICKED_UP" | "AT_HOSPITAL" | "COMPLETED";
  ambulance_number: string;
  hospital_name: string;
  current_lat: number;
  current_lng: number;
  speed: number;
  heading: number;
}
