"""
Synthetic Demo Data Seeder for MediBridge AI
Tagged clearly: "DEMO DATA — NOT REAL PATIENT DATA"

Creates:
- 5 Patients
- 5 Doctors
- 3 Hospitals
- 3 Laboratories
- 3 Pharmacies
- 3 Therapists
- 3 Ambulances
- 10 Appointments
- 5 Medical Records
- 5 Lab Reports
- 3 Emergency Requests
"""
import sys
import os
from datetime import datetime, timedelta, timezone, date

# Add project root to python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.core.database import SessionLocal, Base, engine
from app.core.security import get_password_hash, UserRoleEnum
from app.models.user import User
from app.models.patient import Patient
from app.models.doctor import Doctor
from app.models.hospital import Hospital
from app.models.laboratory import Laboratory, LabBooking
from app.models.pharmacy import Pharmacy, PharmacyOrder
from app.models.therapy import Therapist, TherapySession
from app.models.emergency import Ambulance, EmergencyRequest, GPSTelemetryLog
from app.models.appointment import Appointment, AppointmentEventHistory, AppointmentStatusEnum
from app.models.medical_record import MedicalRecord, RecordTypeEnum
from app.models.consent import Consent, ConsentStatusEnum
from app.models.verification import ProviderVerification
from app.models.audit import AuditLog, AuditActionEnum


def seed():
    print("Initializing database schema...")
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    try:
        # Check if already seeded
        if db.query(User).count() > 0:
            print("Database already contains records. Clearing existing demo records...")
            Base.metadata.drop_all(bind=engine)
            Base.metadata.create_all(bind=engine)

        default_password = get_password_hash("MediBridgeDemo123!")

        print("\n--- SEEDING DEMO DATA (NOT REAL PATIENT DATA) ---")

        # 1. Admin User
        admin_user = User(
            email="admin@medibridge.ai",
            hashed_password=default_password,
            full_name="System Admin [DEMO DATA — NOT REAL PATIENT DATA]",
            role=UserRoleEnum.ADMIN.value,
            phone="+1-555-0100",
            is_active=True
        )
        db.add(admin_user)
        db.flush()

        # 2. Seed 3 Hospitals
        hospitals = []
        hospital_configs = [
            ("City Central General Hospital", "100 Medical Blvd", "Metropolis", "NY", "10001", "+1-555-0201", "+1-555-0911", 150, 45, 12, "HL7_INTEGRATION", 37.7749, -122.4194),
            ("St. Jude Memorial Health Center", "450 Hope Way", "Metropolis", "NY", "10002", "+1-555-0202", "+1-555-0912", 200, 18, 4, "MANUAL_FEED", 37.7833, -122.4167),
            ("Apex University Trauma Center", "789 Campus Drive", "Gotham", "NY", "10003", "+1-555-0203", "+1-555-0913", 320, 82, 28, "HL7_INTEGRATION", 37.7650, -122.4300)
        ]
        for name, addr, city, state, zip_code, phone, helpline, total_beds, avail_beds, icu_beds, src, lat, lng in hospital_configs:
            hosp_user = User(
                email=f"contact@{name.lower().replace(' ', '')[:12]}.org",
                hashed_password=default_password,
                full_name=f"{name} Admin [DEMO DATA]",
                role=UserRoleEnum.HOSPITAL.value,
                phone=phone
            )
            db.add(hosp_user)
            db.flush()

            hosp = Hospital(
                user_id=hosp_user.id,
                name=f"{name} [DEMO DATA]",
                address=addr,
                city=city,
                state=state,
                zip_code=zip_code,
                phone=phone,
                emergency_helpline=helpline,
                total_beds=total_beds,
                available_beds=avail_beds,
                icu_available_beds=icu_beds,
                bed_status_source=src,
                lat=lat,
                lng=lng
            )
            db.add(hosp)
            db.flush()
            hospitals.append(hosp)

        # 3. Seed 5 Doctors
        doctors = []
        doctor_configs = [
            ("Dr. Sarah Jenkins", "CARDIOLOGY", "Metropolis", 150.0, 14, "MD-CAR-9021"),
            ("Dr. Marcus Vance", "NEUROLOGY", "Metropolis", 180.0, 18, "MD-NEU-4412"),
            ("Dr. Elena Rostova", "DERMATOLOGY", "Metropolis", 120.0, 9, "MD-DER-7782"),
            ("Dr. James Patel", "ORTHOPEDICS", "Gotham", 160.0, 12, "MD-ORT-3391"),
            ("Dr. Lisa Chen", "PEDIATRICS", "Gotham", 110.0, 8, "MD-PED-5510")
        ]
        for i, (doc_name, spec, city, fee, exp, lic) in enumerate(doctor_configs):
            doc_user = User(
                email=f"{doc_name.lower().replace(' ', '.').replace('dr.', '')}@medibridge.ai",
                hashed_password=default_password,
                full_name=f"{doc_name} [DEMO DATA]",
                role=UserRoleEnum.DOCTOR.value,
                phone=f"+1-555-030{i+1}"
            )
            db.add(doc_user)
            db.flush()

            doc = Doctor(
                user_id=doc_user.id,
                license_number=lic,
                specialty=spec,
                hospital_id=hospitals[i % len(hospitals)].id,
                city=city,
                consultation_fee=fee,
                years_experience=exp,
                bio=f"Board-certified {spec.title()} specialist with {exp} years of clinical expertise [DEMO DATA].",
                is_available=True,
                verification_status="VERIFIED"
            )
            db.add(doc)
            db.flush()
            doctors.append(doc)

            # Record verification
            ver = ProviderVerification(
                user_id=doc_user.id,
                document_type="MEDICAL_LICENSE",
                document_number=lic,
                status="VERIFIED",
                verified_by_user_id=admin_user.id,
                submitted_at=datetime.now(timezone.utc) - timedelta(days=60),
                reviewed_at=datetime.now(timezone.utc) - timedelta(days=58)
            )
            db.add(ver)

        # 4. Seed 5 Patients
        patients = []
        patient_configs = [
            ("Johnathan Reed", "1985-04-12", "MALE", "O_POSITIVE", "Penicillin", "Hypertension"),
            ("Emily Thorne", "1992-09-24", "FEMALE", "A_POSITIVE", "Peanuts", "Mild Asthma"),
            ("Robert Sterling", "1968-11-03", "MALE", "B_NEGATIVE", "Sulfa drugs", "Type 2 Diabetes"),
            ("Sophia Martinez", "2000-01-15", "FEMALE", "AB_POSITIVE", "None", "None"),
            ("David Kim", "1977-07-30", "MALE", "O_NEGATIVE", "Latex, Aspirin", "Hyperlipidemia")
        ]
        for i, (p_name, dob, gender, blood, allergies, conditions) in enumerate(patient_configs):
            p_user = User(
                email=f"{p_name.lower().replace(' ', '.')}@example.com",
                hashed_password=default_password,
                full_name=f"{p_name} [DEMO DATA — NOT REAL PATIENT DATA]",
                role=UserRoleEnum.PATIENT.value,
                phone=f"+1-555-040{i+1}"
            )
            db.add(p_user)
            db.flush()

            patient = Patient(
                user_id=p_user.id,
                date_of_birth=date.fromisoformat(dob),
                gender=gender,
                blood_group=blood,
                emergency_contact_name="Family Contact [DEMO]",
                emergency_contact_phone=f"+1-555-999{i+1}",
                address=f"{100 + i * 25} Broadway Ave, Metropolis, NY",
                allergies=f"{allergies} [DEMO DATA — NOT REAL PATIENT DATA]",
                chronic_conditions=f"{conditions} [DEMO DATA — NOT REAL PATIENT DATA]"
            )
            db.add(patient)
            db.flush()
            patients.append(patient)

        # 5. Seed 3 Laboratories
        labs = []
        lab_configs = [
            ("Quest Diagnostics Hub", "120 Laboratory Lane", "Metropolis", "+1-555-0501"),
            ("BioReference Clinical Labs", "340 Research Blvd", "Metropolis", "+1-555-0502"),
            ("LabCorp Specialized Center", "890 Science Park", "Gotham", "+1-555-0503")
        ]
        for name, addr, city, phone in lab_configs:
            lab_user = User(
                email=f"info@{name.lower().replace(' ', '')[:10]}.com",
                hashed_password=default_password,
                full_name=f"{name} [DEMO DATA]",
                role=UserRoleEnum.LAB.value,
                phone=phone
            )
            db.add(lab_user)
            db.flush()

            lab = Laboratory(
                user_id=lab_user.id,
                name=f"{name} [DEMO DATA]",
                address=addr,
                city=city,
                phone=phone,
                accreditation="CAP & CLIA Accredited",
                catalog_json='[{"test": "Comprehensive Metabolic Panel", "price": 45.0, "price_type": "VERIFIED"}, {"test": "Lipid Panel", "price": 35.0, "price_type": "VERIFIED"}, {"test": "HbA1c Diabetes Screen", "price": 40.0, "price_type": "VERIFIED"}]',
                verification_status="VERIFIED"
            )
            db.add(lab)
            db.flush()
            labs.append(lab)

        # 6. Seed 3 Pharmacies
        pharmacies = []
        pharm_configs = [
            ("CareFirst Health Pharmacy", "210 Main St", "Metropolis", "+1-555-0601", "PHARM-MET-101"),
            ("MetroCare Rx Express", "550 5th Ave", "Metropolis", "+1-555-0602", "PHARM-MET-102"),
            ("Gotham Community Pharmacy", "770 Elm St", "Gotham", "+1-555-0603", "PHARM-GOT-103")
        ]
        for name, addr, city, phone, lic in pharm_configs:
            ph_user = User(
                email=f"orders@{name.lower().replace(' ', '')[:10]}.com",
                hashed_password=default_password,
                full_name=f"{name} [DEMO DATA]",
                role=UserRoleEnum.PHARMACY.value,
                phone=phone
            )
            db.add(ph_user)
            db.flush()

            pharm = Pharmacy(
                user_id=ph_user.id,
                name=f"{name} [DEMO DATA]",
                address=addr,
                city=city,
                phone=phone,
                license_number=lic,
                inventory_json='[{"medication": "Lisinopril 10mg", "stock": 500, "price": 12.0}, {"medication": "Metformin 500mg", "stock": 450, "price": 10.0}, {"medication": "Amoxicillin 500mg", "stock": 300, "price": 18.5}]'
            )
            db.add(pharm)
            db.flush()
            pharmacies.append(pharm)

        # 7. Seed 3 Therapists
        therapists = []
        therapist_configs = [
            ("Dr. Mark Holbrook", "PHYSIOTHERAPY", "Metropolis", 85.0, "LIC-PT-3301"),
            ("Dr. Rachel Weisz", "MENTAL_HEALTH", "Metropolis", 130.0, "LIC-MH-8812"),
            ("Dr. Kevin Owens", "REHABILITATION", "Gotham", 95.0, "LIC-RH-4402")
        ]
        for name, spec, city, fee, lic in therapist_configs:
            th_user = User(
                email=f"{name.lower().replace(' ', '.').replace('dr.', '')}@medibridge.ai",
                hashed_password=default_password,
                full_name=f"{name} [DEMO DATA]",
                role=UserRoleEnum.THERAPIST.value,
                phone="+1-555-0701"
            )
            db.add(th_user)
            db.flush()

            therapist = Therapist(
                user_id=th_user.id,
                license_number=lic,
                specialty_type=spec,
                city=city,
                consultation_fee=fee,
                bio=f"Certified healthcare therapist in {spec.title()} [DEMO DATA]."
            )
            db.add(therapist)
            db.flush()
            therapists.append(therapist)

        # 8. Seed 3 Ambulances with Simulated GPS
        ambulances = []
        amb_configs = [
            ("MED-AMB-01", "ALS_ADVANCED", hospitals[0].id, 37.7755, -122.4180, 52.0, 90.0),
            ("MED-AMB-02", "CRITICAL_CARE", hospitals[1].id, 37.7840, -122.4150, 0.0, 0.0),
            ("MED-AMB-03", "BLS_BASIC", hospitals[2].id, 37.7660, -122.4280, 48.0, 180.0)
        ]
        for veh_num, model, hosp_id, lat, lng, spd, head in amb_configs:
            amb_user = User(
                email=f"{veh_num.lower().replace('-', '')}@medibridge.ai",
                hashed_password=default_password,
                full_name=f"Ambulance Unit {veh_num} [DEMO DATA]",
                role=UserRoleEnum.AMBULANCE.value,
                phone="+1-555-0801"
            )
            db.add(amb_user)
            db.flush()

            amb = Ambulance(
                user_id=amb_user.id,
                vehicle_number=veh_num,
                model_type=model,
                hospital_id=hosp_id,
                status="AVAILABLE",
                current_lat=lat,
                current_lng=lng,
                speed=spd,
                heading=head,
                accuracy=4.5,
                last_ping_at=datetime.now(timezone.utc)
            )
            db.add(amb)
            db.flush()
            ambulances.append(amb)

            # Initial GPS log
            glog = GPSTelemetryLog(
                ambulance_id=amb.id,
                lat=lat,
                lng=lng,
                speed=spd,
                heading=head,
                accuracy=4.5,
                timestamp=datetime.now(timezone.utc)
            )
            db.add(glog)

        # 9. Seed 10 Appointments (Varied Statuses)
        statuses = [
            AppointmentStatusEnum.COMPLETED.value,
            AppointmentStatusEnum.COMPLETED.value,
            AppointmentStatusEnum.CONFIRMED.value,
            AppointmentStatusEnum.CHECKED_IN.value,
            AppointmentStatusEnum.SCHEDULED.value,
            AppointmentStatusEnum.SCHEDULED.value,
            AppointmentStatusEnum.MISSED.value,
            AppointmentStatusEnum.CANCELLED.value,
            AppointmentStatusEnum.IN_PROGRESS.value,
            AppointmentStatusEnum.SCHEDULED.value
        ]
        for i in range(10):
            p = patients[i % len(patients)]
            d = doctors[i % len(doctors)]
            sched_time = datetime.now(timezone.utc) + timedelta(days=(i - 3), hours=9 + (i % 6))
            end_time = sched_time + timedelta(minutes=30)
            status_val = statuses[i]

            appt = Appointment(
                patient_id=p.id,
                doctor_id=d.id,
                hospital_id=d.hospital_id,
                scheduled_time=sched_time,
                end_time=end_time,
                status=status_val,
                reason=f"Clinical Consultation #{i+1} [DEMO DATA — NOT REAL PATIENT DATA]",
                notes="Patient follow-up and diagnostic evaluation [DEMO DATA].",
                cancellation_reason="Patient missed grace period" if status_val == AppointmentStatusEnum.MISSED.value else None
            )
            db.add(appt)
            db.flush()

            # Event History
            hist = AppointmentEventHistory(
                appointment_id=appt.id,
                previous_status=None,
                new_status=status_val,
                changed_by_user_id=d.user_id,
                note=f"Status set to {status_val}"
            )
            db.add(hist)

        # 10. Seed 5 Medical Records
        records_data = [
            (patients[0].id, doctors[0].id, RecordTypeEnum.CONSULTATION.value, "Cardiovascular Evaluation", "Resting ECG showed normal sinus rhythm. Advised lifestyle modifications. [DEMO DATA — NOT REAL PATIENT DATA]", "I10"),
            (patients[1].id, doctors[1].id, RecordTypeEnum.CONSULTATION.value, "Migraine Assessment", "Occasional visual aura with unilateral throbbing headache. [DEMO DATA — NOT REAL PATIENT DATA]", "G43.9"),
            (patients[2].id, doctors[2].id, RecordTypeEnum.PRESCRIPTION.value, "Dermatitis Prescription", "Prescribed Hydrocortisone 1% topical cream for 7 days. [DEMO DATA — NOT REAL PATIENT DATA]", "L20.9"),
            (patients[3].id, doctors[3].id, RecordTypeEnum.LAB_REPORT.value, "Knee Joint MRI Diagnostic", "Intact ACL and meniscus. Minor patellar tendinopathy. [DEMO DATA — NOT REAL PATIENT DATA]", "M25.561"),
            (patients[4].id, doctors[4].id, RecordTypeEnum.DISCHARGE_SUMMARY.value, "Routine Annual Health Summary", "Normal vitals. Blood glucose and lipid profile within acceptable limits. [DEMO DATA — NOT REAL PATIENT DATA]", "Z00.00")
        ]
        for pid, did, rtype, title, desc, diag in records_data:
            rec = MedicalRecord(
                patient_id=pid,
                created_by_doctor_id=did,
                record_type=rtype,
                title=f"{title} [DEMO DATA]",
                description=desc,
                diagnosis_codes=diag,
                prescription_data="[DEMO MEDICATION: Standard Regimen]" if rtype == RecordTypeEnum.PRESCRIPTION.value else None
            )
            db.add(rec)

        # 11. Seed Consents
        # Patient 0 grants active consent to Doctor 0 and Doctor 1
        c1 = Consent(
            patient_id=patients[0].id,
            provider_user_id=doctors[0].user_id,
            purpose="Routine Cardiology Consultation [DEMO DATA]",
            data_scope="ALL_RECORDS",
            status=ConsentStatusEnum.ACTIVE.value,
            expires_at=datetime.now(timezone.utc) + timedelta(days=90)
        )
        c2 = Consent(
            patient_id=patients[1].id,
            provider_user_id=doctors[1].user_id,
            purpose="Neurology Specialty Review [DEMO DATA]",
            data_scope="ALL_RECORDS",
            status=ConsentStatusEnum.ACTIVE.value,
            expires_at=datetime.now(timezone.utc) + timedelta(days=60)
        )
        db.add(c1)
        db.add(c2)

        # 12. Seed 5 Lab Reports
        for i in range(5):
            p = patients[i % len(patients)]
            l = labs[i % len(labs)]
            lbook = LabBooking(
                patient_id=p.id,
                lab_id=l.id,
                test_name=["Comprehensive Metabolic Panel", "Complete Blood Count", "Lipid Panel", "Thyroid Profile", "HbA1c"][i],
                sample_collection_type="HOME_COLLECTION",
                price=45.0,
                price_type="VERIFIED",
                status="COMPLETED",
                scheduled_date=datetime.now(timezone.utc) - timedelta(days=i * 2),
                results_summary="All biometric markers within normal physiological baseline range [DEMO DATA — NOT REAL PATIENT DATA]."
            )
            db.add(lbook)

        # 13. Seed 3 Emergency Requests
        emergencies_data = [
            ("Alice Smith", "+1-555-0991", 37.7780, -122.4170, "120 Market St, Metropolis", "Acute severe chest discomfort and dizziness", "CRITICAL", "EN_ROUTE", ambulances[0].id, hospitals[0].id),
            ("David Cooper", "+1-555-0992", 37.7850, -122.4120, "450 Geary St, Metropolis", "Suspected limb fracture after fall from height", "HIGH", "AMBULANCE_ASSIGNED", ambulances[1].id, hospitals[1].id),
            ("Maria Garcia", "+1-555-0993", 37.7680, -122.4250, "880 Mission St, Metropolis", "High fever with breathing distress", "HIGH", "HOSPITAL_SELECTED", ambulances[2].id, hospitals[2].id)
        ]
        for caller, phone, lat, lng, addr, comp, sev, st, amb_id, hosp_id in emergencies_data:
            em = EmergencyRequest(
                caller_name=caller,
                caller_phone=phone,
                pickup_lat=lat,
                pickup_lng=lng,
                pickup_address=addr,
                chief_complaint=f"{comp} [DEMO DATA — NOT REAL PATIENT DATA]",
                severity_level=sev,
                state=st,
                ambulance_id=amb_id,
                hospital_id=hosp_id
            )
            db.add(em)

        db.commit()
        print("✅ Demo data seeded successfully with 5 Patients, 5 Doctors, 3 Hospitals, 3 Labs, 3 Pharmacies, 3 Therapists, 3 Ambulances, 10 Appointments, 5 Records, 5 Lab Reports, 3 Emergency Requests.")

    except Exception as e:
        db.rollback()
        print(f"❌ Error seeding database: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed()
