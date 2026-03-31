-- =============================================================
-- AI Academic Agent — Full Database Schema Migration
-- Applied to Supabase PostgreSQL
-- =============================================================

-- Enable pgvector extension for RAG
CREATE EXTENSION IF NOT EXISTS vector;

-- =============================================================
-- 1. Core Identity Tables
-- =============================================================

-- Students
CREATE TABLE IF NOT EXISTS students (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  roll_number VARCHAR UNIQUE NOT NULL,
  name VARCHAR NOT NULL,
  email VARCHAR UNIQUE NOT NULL,
  phone VARCHAR,
  department VARCHAR NOT NULL,
  year INT NOT NULL,
  semester INT NOT NULL,
  section VARCHAR,
  cgpa FLOAT DEFAULT 0.0,
  status VARCHAR DEFAULT 'active'
);

-- Faculty
CREATE TABLE IF NOT EXISTS faculty (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  employee_id VARCHAR UNIQUE NOT NULL,
  name VARCHAR NOT NULL,
  email VARCHAR UNIQUE NOT NULL,
  department VARCHAR NOT NULL,
  designation VARCHAR,
  cabin_number VARCHAR,
  office_hours VARCHAR
);

-- Parents
CREATE TABLE IF NOT EXISTS parents (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name VARCHAR NOT NULL,
  email VARCHAR UNIQUE NOT NULL,
  phone VARCHAR,
  linked_student_id UUID REFERENCES students(id),
  relation VARCHAR  -- 'father', 'mother', 'guardian'
);

-- =============================================================
-- 2. Academic Tables
-- =============================================================

-- Courses
CREATE TABLE IF NOT EXISTS courses (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  course_code VARCHAR UNIQUE NOT NULL,
  course_name VARCHAR NOT NULL,
  department VARCHAR NOT NULL,
  semester INT NOT NULL,
  credits INT NOT NULL,
  faculty_id UUID REFERENCES faculty(id)
);

-- Enrollments (pivot between student and course)
CREATE TABLE IF NOT EXISTS enrollments (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  student_id UUID REFERENCES students(id),
  course_id UUID REFERENCES courses(id),
  academic_year VARCHAR NOT NULL,
  status VARCHAR DEFAULT 'active'
);

-- Grades
CREATE TABLE IF NOT EXISTS grades (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  enrollment_id UUID REFERENCES enrollments(id),
  internal_marks FLOAT,
  external_marks FLOAT,
  total FLOAT,
  grade VARCHAR,
  exam_type VARCHAR,  -- 'internal', 'external', 'supplementary'
  academic_year VARCHAR
);

-- Attendance
CREATE TABLE IF NOT EXISTS attendance (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  enrollment_id UUID REFERENCES enrollments(id),
  total_classes INT DEFAULT 0,
  attended INT DEFAULT 0,
  percentage FLOAT GENERATED ALWAYS AS (
    CASE WHEN total_classes > 0 THEN (attended::float / total_classes * 100) ELSE 0 END
  ) STORED,
  status VARCHAR  -- 'regular', 'shortage', 'detained'
);

-- =============================================================
-- 3. Library Tables
-- =============================================================

-- Books
CREATE TABLE IF NOT EXISTS books (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  isbn VARCHAR UNIQUE,
  title VARCHAR NOT NULL,
  author VARCHAR,
  category VARCHAR,
  total_copies INT DEFAULT 1,
  available_copies INT DEFAULT 1
);

-- Library Transactions
CREATE TABLE IF NOT EXISTS library_transactions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  student_id UUID REFERENCES students(id),
  book_id UUID REFERENCES books(id),
  issued_on DATE NOT NULL,
  due_date DATE NOT NULL,
  returned_on DATE,
  fine_amount FLOAT DEFAULT 0.0,
  status VARCHAR DEFAULT 'issued'  -- 'issued', 'returned', 'overdue'
);

-- =============================================================
-- 4. Finance Tables
-- =============================================================

-- Fees
CREATE TABLE IF NOT EXISTS fees (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  student_id UUID REFERENCES students(id),
  fee_type VARCHAR NOT NULL,  -- 'tuition', 'hostel', 'exam', 'library'
  amount FLOAT NOT NULL,
  paid_amount FLOAT DEFAULT 0.0,
  due_date DATE,
  paid_on DATE,
  status VARCHAR DEFAULT 'pending',  -- 'pending', 'paid', 'partial', 'overdue'
  semester VARCHAR
);

-- Scholarships
CREATE TABLE IF NOT EXISTS scholarships (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  student_id UUID REFERENCES students(id),
  name VARCHAR NOT NULL,
  amount FLOAT NOT NULL,
  status VARCHAR DEFAULT 'active',
  awarded_on DATE
);

-- =============================================================
-- 5. Placement Tables
-- =============================================================

-- Placement Drives
CREATE TABLE IF NOT EXISTS placement_drives (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_name VARCHAR NOT NULL,
  role VARCHAR NOT NULL,
  ctc FLOAT,
  drive_date DATE,
  application_deadline DATE,
  min_cgpa FLOAT DEFAULT 0.0,
  backlog_allowed INT DEFAULT 0,
  eligible_departments TEXT[],  -- array: ['CS', 'IT', 'ENTC']
  status VARCHAR DEFAULT 'upcoming'  -- 'upcoming', 'active', 'completed'
);

-- Placement Applications
CREATE TABLE IF NOT EXISTS placement_applications (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  student_id UUID REFERENCES students(id),
  drive_id UUID REFERENCES placement_drives(id),
  applied_on DATE DEFAULT CURRENT_DATE,
  round_status VARCHAR,  -- 'applied', 'shortlisted', 'interview', 'rejected'
  final_status VARCHAR   -- 'selected', 'not_selected', 'in_progress'
);

-- =============================================================
-- 6. Notices Table (feeds RAG pipeline)
-- =============================================================

CREATE TABLE IF NOT EXISTS notices (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  title VARCHAR NOT NULL,
  category VARCHAR,  -- 'academic', 'finance', 'placement', 'general', 'holiday'
  content TEXT,
  file_url VARCHAR,  -- Supabase Storage path
  posted_by UUID REFERENCES faculty(id),
  posted_on DATE DEFAULT CURRENT_DATE,
  target_audience VARCHAR DEFAULT 'all'  -- 'all', 'CS', 'final_year', 'students', etc.
);
