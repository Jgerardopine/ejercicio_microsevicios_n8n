-- Script de inicialización de la base de datos
-- Sistema de Gestión de Citas

-- Crear tabla de pacientes
CREATE TABLE IF NOT EXISTS patients (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    email VARCHAR(100),
    phone VARCHAR(20) NOT NULL,
    telegram_id VARCHAR(50) UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Crear tabla de doctores
CREATE TABLE IF NOT EXISTS doctors (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    specialty VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    phone VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Crear tabla de citas
CREATE TABLE IF NOT EXISTS appointments (
    id SERIAL PRIMARY KEY,
    patient_id INTEGER REFERENCES patients(id) ON DELETE CASCADE,
    doctor_id INTEGER REFERENCES doctors(id) ON DELETE CASCADE,
    appointment_date TIMESTAMP NOT NULL,
    status VARCHAR(20) DEFAULT 'scheduled' CHECK (status IN ('scheduled', 'confirmed', 'cancelled', 'completed')),
    reason TEXT,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Crear tabla de notificaciones
CREATE TABLE IF NOT EXISTS notifications (
    id SERIAL PRIMARY KEY,
    appointment_id INTEGER REFERENCES appointments(id) ON DELETE CASCADE,
    notification_type VARCHAR(50) NOT NULL,
    message TEXT NOT NULL,
    sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) DEFAULT 'sent' CHECK (status IN ('sent', 'failed', 'pending'))
);

-- Crear índices para mejorar rendimiento
CREATE INDEX idx_appointments_patient ON appointments(patient_id);
CREATE INDEX idx_appointments_doctor ON appointments(doctor_id);
CREATE INDEX idx_appointments_date ON appointments(appointment_date);
CREATE INDEX idx_appointments_status ON appointments(status);
CREATE INDEX idx_patients_telegram ON patients(telegram_id);
CREATE INDEX idx_notifications_appointment ON notifications(appointment_id);

-- Insertar datos de prueba

-- Doctores
INSERT INTO doctors (name, specialty, email, phone) VALUES
('Dr. Juan Pérez', 'Medicina General', 'juan.perez@clinica.com', '+52-555-1234'),
('Dra. María González', 'Pediatría', 'maria.gonzalez@clinica.com', '+52-555-5678'),
('Dr. Carlos Ramírez', 'Cardiología', 'carlos.ramirez@clinica.com', '+52-555-9012'),
('Dra. Ana López', 'Dermatología', 'ana.lopez@clinica.com', '+52-555-3456');

-- Pacientes de ejemplo
INSERT INTO patients (name, email, phone, telegram_id) VALUES
('Pedro Martínez', 'pedro.martinez@email.com', '+52-555-1111', NULL),
('Laura Sánchez', 'laura.sanchez@email.com', '+52-555-2222', NULL),
('Roberto Torres', 'roberto.torres@email.com', '+52-555-3333', NULL);

-- Citas de ejemplo
INSERT INTO appointments (patient_id, doctor_id, appointment_date, status, reason) VALUES
(1, 1, CURRENT_TIMESTAMP + INTERVAL '2 days', 'scheduled', 'Revisión general'),
(2, 2, CURRENT_TIMESTAMP + INTERVAL '3 days', 'confirmed', 'Control pediátrico'),
(3, 3, CURRENT_TIMESTAMP + INTERVAL '5 days', 'scheduled', 'Examen cardiológico');

-- Función para actualizar timestamp automáticamente
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Triggers para actualización automática
CREATE TRIGGER update_patients_updated_at BEFORE UPDATE ON patients
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_doctors_updated_at BEFORE UPDATE ON doctors
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_appointments_updated_at BEFORE UPDATE ON appointments
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Comentarios en las tablas
COMMENT ON TABLE patients IS 'Tabla de pacientes registrados en el sistema';
COMMENT ON TABLE doctors IS 'Tabla de doctores disponibles';
COMMENT ON TABLE appointments IS 'Tabla principal de citas médicas';
COMMENT ON TABLE notifications IS 'Registro de notificaciones enviadas';

-- Vista para citas con información completa
CREATE OR REPLACE VIEW appointments_full AS
SELECT 
    a.id,
    a.appointment_date,
    a.status,
    a.reason,
    a.notes,
    p.name as patient_name,
    p.phone as patient_phone,
    p.telegram_id as patient_telegram,
    d.name as doctor_name,
    d.specialty as doctor_specialty
FROM appointments a
JOIN patients p ON a.patient_id = p.id
JOIN doctors d ON a.doctor_id = d.id;

-- Función para obtener citas próximas
CREATE OR REPLACE FUNCTION get_upcoming_appointments(days_ahead INTEGER DEFAULT 7)
RETURNS TABLE (
    appointment_id INTEGER,
    patient_name VARCHAR,
    doctor_name VARCHAR,
    appointment_date TIMESTAMP,
    status VARCHAR
) AS $$
BEGIN
    RETURN QUERY
    SELECT 
        a.id,
        p.name,
        d.name,
        a.appointment_date,
        a.status
    FROM appointments a
    JOIN patients p ON a.patient_id = p.id
    JOIN doctors d ON a.doctor_id = d.id
    WHERE a.appointment_date BETWEEN CURRENT_TIMESTAMP 
        AND CURRENT_TIMESTAMP + (days_ahead || ' days')::INTERVAL
    ORDER BY a.appointment_date;
END;
$$ LANGUAGE plpgsql;
