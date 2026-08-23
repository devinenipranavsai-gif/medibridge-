"""Initial schema migration for MediBridge AI

Revision ID: 001_initial_schema
Revises: 
Create Date: 2026-08-23 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '001_initial_schema'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Users
    op.create_table(
        'users',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('email', sa.String(length=255), nullable=False, unique=True),
        sa.Column('hashed_password', sa.String(length=255), nullable=False),
        sa.Column('full_name', sa.String(length=255), nullable=False),
        sa.Column('role', sa.String(length=50), nullable=False),
        sa.Column('phone', sa.String(length=50), nullable=True),
        sa.Column('is_active', sa.Boolean(), nullable=False, default=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False)
    )
    op.create_index('ix_users_email', 'users', ['email'], unique=True)
    op.create_index('ix_users_role', 'users', ['role'])

    # Hospitals
    op.create_table(
        'hospitals',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('user_id', sa.String(length=36), sa.ForeignKey('users.id', ondelete='CASCADE'), unique=True, nullable=False),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('address', sa.String(length=500), nullable=False),
        sa.Column('city', sa.String(length=100), nullable=False),
        sa.Column('state', sa.String(length=100), nullable=False),
        sa.Column('zip_code', sa.String(length=20), nullable=True),
        sa.Column('phone', sa.String(length=50), nullable=False),
        sa.Column('emergency_helpline', sa.String(length=50), nullable=False),
        sa.Column('total_beds', sa.Integer(), nullable=False, default=100),
        sa.Column('available_beds', sa.Integer(), nullable=False, default=20),
        sa.Column('icu_available_beds', sa.Integer(), nullable=False, default=5),
        sa.Column('bed_status_source', sa.String(length=50), nullable=False, default='UNKNOWN'),
        sa.Column('lat', sa.Float(), nullable=False, default=37.7749),
        sa.Column('lng', sa.Float(), nullable=False, default=-122.4194),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False)
    )
    op.create_index('ix_hospitals_city', 'hospitals', ['city'])

    # Doctors
    op.create_table(
        'doctors',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('user_id', sa.String(length=36), sa.ForeignKey('users.id', ondelete='CASCADE'), unique=True, nullable=False),
        sa.Column('license_number', sa.String(length=100), unique=True, nullable=False),
        sa.Column('specialty', sa.String(length=100), nullable=False),
        sa.Column('hospital_id', sa.String(length=36), sa.ForeignKey('hospitals.id', ondelete='SET NULL'), nullable=True),
        sa.Column('city', sa.String(length=100), nullable=False),
        sa.Column('consultation_fee', sa.Float(), nullable=False, default=50.0),
        sa.Column('bio', sa.Text(), nullable=True),
        sa.Column('years_experience', sa.Integer(), nullable=False, default=5),
        sa.Column('is_available', sa.Boolean(), nullable=False, default=True),
        sa.Column('verification_status', sa.String(length=50), nullable=False, default='PENDING'),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False)
    )
    op.create_index('ix_doctors_specialty', 'doctors', ['specialty'])
    op.create_index('ix_doctors_city', 'doctors', ['city'])

    # Patients
    op.create_table(
        'patients',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('user_id', sa.String(length=36), sa.ForeignKey('users.id', ondelete='CASCADE'), unique=True, nullable=False),
        sa.Column('date_of_birth', sa.Date(), nullable=True),
        sa.Column('gender', sa.String(length=20), nullable=True),
        sa.Column('blood_group', sa.String(length=10), nullable=True),
        sa.Column('emergency_contact_name', sa.String(length=255), nullable=True),
        sa.Column('emergency_contact_phone', sa.String(length=50), nullable=True),
        sa.Column('address', sa.String(length=500), nullable=True),
        sa.Column('allergies', sa.Text(), nullable=True),
        sa.Column('chronic_conditions', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False)
    )

    # Appointments
    op.create_table(
        'appointments',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('patient_id', sa.String(length=36), sa.ForeignKey('patients.id', ondelete='CASCADE'), nullable=False),
        sa.Column('doctor_id', sa.String(length=36), sa.ForeignKey('doctors.id', ondelete='CASCADE'), nullable=False),
        sa.Column('hospital_id', sa.String(length=36), sa.ForeignKey('hospitals.id', ondelete='SET NULL'), nullable=True),
        sa.Column('scheduled_time', sa.DateTime(), nullable=False),
        sa.Column('end_time', sa.DateTime(), nullable=False),
        sa.Column('status', sa.String(length=50), nullable=False, default='SCHEDULED'),
        sa.Column('reason', sa.Text(), nullable=False),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('cancellation_reason', sa.Text(), nullable=True),
        sa.Column('checked_in_at', sa.DateTime(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False)
    )
    op.create_index('ix_appointments_status', 'appointments', ['status'])
    op.create_index('ix_doctor_slot', 'appointments', ['doctor_id', 'scheduled_time'])

    # Appointment Event History
    op.create_table(
        'appointment_event_history',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('appointment_id', sa.String(length=36), sa.ForeignKey('appointments.id', ondelete='CASCADE'), nullable=False),
        sa.Column('previous_status', sa.String(length=50), nullable=True),
        sa.Column('new_status', sa.String(length=50), nullable=False),
        sa.Column('changed_by_user_id', sa.String(length=36), sa.ForeignKey('users.id', ondelete='SET NULL'), nullable=True),
        sa.Column('note', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False)
    )

    # Medical Records
    op.create_table(
        'medical_records',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('patient_id', sa.String(length=36), sa.ForeignKey('patients.id', ondelete='CASCADE'), nullable=False),
        sa.Column('created_by_doctor_id', sa.String(length=36), sa.ForeignKey('doctors.id', ondelete='SET NULL'), nullable=True),
        sa.Column('record_type', sa.String(length=50), nullable=False, default='CONSULTATION'),
        sa.Column('title', sa.String(length=255), nullable=False),
        sa.Column('description', sa.Text(), nullable=False),
        sa.Column('diagnosis_codes', sa.String(length=255), nullable=True),
        sa.Column('prescription_data', sa.Text(), nullable=True),
        sa.Column('file_url', sa.String(length=500), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False)
    )

    # Consents
    op.create_table(
        'consents',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('patient_id', sa.String(length=36), sa.ForeignKey('patients.id', ondelete='CASCADE'), nullable=False),
        sa.Column('provider_user_id', sa.String(length=36), sa.ForeignKey('users.id', ondelete='CASCADE'), nullable=False),
        sa.Column('purpose', sa.String(length=255), nullable=False),
        sa.Column('data_scope', sa.String(length=255), nullable=False, default='ALL_RECORDS'),
        sa.Column('granted_at', sa.DateTime(), nullable=False),
        sa.Column('expires_at', sa.DateTime(), nullable=True),
        sa.Column('status', sa.String(length=50), nullable=False, default='ACTIVE'),
        sa.Column('revoked_at', sa.DateTime(), nullable=True),
        sa.Column('revocation_reason', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False)
    )

    # Ambulances & Telemetry
    op.create_table(
        'ambulances',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('user_id', sa.String(length=36), sa.ForeignKey('users.id', ondelete='CASCADE'), unique=True, nullable=False),
        sa.Column('vehicle_number', sa.String(length=50), unique=True, nullable=False),
        sa.Column('model_type', sa.String(length=50), nullable=False, default='ALS_ADVANCED'),
        sa.Column('hospital_id', sa.String(length=36), sa.ForeignKey('hospitals.id', ondelete='SET NULL'), nullable=True),
        sa.Column('status', sa.String(length=50), nullable=False, default='AVAILABLE'),
        sa.Column('is_active', sa.Boolean(), nullable=False, default=True),
        sa.Column('current_lat', sa.Float(), nullable=False, default=37.7749),
        sa.Column('current_lng', sa.Float(), nullable=False, default=-122.4194),
        sa.Column('speed', sa.Float(), nullable=False, default=0.0),
        sa.Column('heading', sa.Float(), nullable=False, default=0.0),
        sa.Column('accuracy', sa.Float(), nullable=False, default=5.0),
        sa.Column('last_ping_at', sa.DateTime(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False)
    )

    # Emergency Requests
    op.create_table(
        'emergency_requests',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('patient_id', sa.String(length=36), sa.ForeignKey('patients.id', ondelete='SET NULL'), nullable=True),
        sa.Column('hospital_id', sa.String(length=36), sa.ForeignKey('hospitals.id', ondelete='SET NULL'), nullable=True),
        sa.Column('ambulance_id', sa.String(length=36), sa.ForeignKey('ambulances.id', ondelete='SET NULL'), nullable=True),
        sa.Column('caller_name', sa.String(length=255), nullable=False),
        sa.Column('caller_phone', sa.String(length=50), nullable=False),
        sa.Column('pickup_lat', sa.Float(), nullable=False),
        sa.Column('pickup_lng', sa.Float(), nullable=False),
        sa.Column('pickup_address', sa.String(length=500), nullable=False),
        sa.Column('state', sa.String(length=50), nullable=False, default='CREATED'),
        sa.Column('severity_level', sa.String(length=50), nullable=False, default='HIGH'),
        sa.Column('chief_complaint', sa.Text(), nullable=False),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False)
    )

    # Audit Logs
    op.create_table(
        'audit_logs',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('user_id', sa.String(length=36), sa.ForeignKey('users.id', ondelete='SET NULL'), nullable=True),
        sa.Column('action', sa.String(length=50), nullable=False),
        sa.Column('resource_type', sa.String(length=50), nullable=True),
        sa.Column('resource_id', sa.String(length=100), nullable=True),
        sa.Column('ip_address', sa.String(length=50), nullable=True),
        sa.Column('user_agent', sa.String(length=255), nullable=True),
        sa.Column('details', sa.Text(), nullable=True),
        sa.Column('timestamp', sa.DateTime(), nullable=False)
    )
    op.create_index('ix_audit_logs_action', 'audit_logs', ['action'])
    op.create_index('ix_audit_logs_timestamp', 'audit_logs', ['timestamp'])


def downgrade() -> None:
    op.drop_table('audit_logs')
    op.drop_table('emergency_requests')
    op.drop_table('ambulances')
    op.drop_table('consents')
    op.drop_table('medical_records')
    op.drop_table('appointment_event_history')
    op.drop_table('appointments')
    op.drop_table('patients')
    op.drop_table('doctors')
    op.drop_table('hospitals')
    op.drop_table('users')
