-- =============================================================
-- AI Academic Agent — Mock Seed Data for Demo
-- =============================================================

-- =============================================================
-- Faculty
-- =============================================================
INSERT INTO faculty (id, employee_id, name, email, department, designation, cabin_number, office_hours)
VALUES
  ('f1000000-0000-0000-0000-000000000001', 'FAC001', 'Dr. Meera Kulkarni', 'meera.kulkarni@college.edu', 'CS', 'Professor', 'C-201', 'Mon-Fri 10:00-12:00'),
  ('f1000000-0000-0000-0000-000000000002', 'FAC002', 'Prof. Rajesh Nair', 'rajesh.nair@college.edu', 'IT', 'Associate Professor', 'C-305', 'Tue-Thu 14:00-16:00'),
  ('f1000000-0000-0000-0000-000000000003', 'FAC003', 'Dr. Sunita Deshmukh', 'sunita.deshmukh@college.edu', 'CS', 'Assistant Professor', 'C-210', 'Mon-Wed 11:00-13:00')
ON CONFLICT DO NOTHING;

-- =============================================================
-- Students (3 demo personas from PRD)
-- =============================================================
INSERT INTO students (id, roll_number, name, email, phone, department, year, semester, section, cgpa, status)
VALUES
  ('a1000000-0000-0000-0000-000000000001', 'CS2021001', 'Arjun Sharma', 'arjun.sharma@college.edu', '9876543210', 'CS', 3, 5, 'A', 7.2, 'active'),
  ('a1000000-0000-0000-0000-000000000002', 'IT2021002', 'Priya Patel', 'priya.patel@college.edu', '9876543211', 'IT', 3, 6, 'A', 8.8, 'active'),
  ('a1000000-0000-0000-0000-000000000003', 'CS2021003', 'Ravi More', 'ravi.more@college.edu', '9876543212', 'CS', 3, 5, 'B', 8.4, 'active')
ON CONFLICT DO NOTHING;

-- =============================================================
-- Parents
-- =============================================================
INSERT INTO parents (id, name, email, phone, linked_student_id, relation)
VALUES
  ('91000000-0000-0000-0000-000000000001', 'Suresh Sharma', 'suresh.sharma@gmail.com', '9876543220', 'a1000000-0000-0000-0000-000000000001', 'father'),
  ('91000000-0000-0000-0000-000000000002', 'Anita Patel', 'anita.patel@gmail.com', '9876543221', 'a1000000-0000-0000-0000-000000000002', 'mother')
ON CONFLICT DO NOTHING;

-- =============================================================
-- Courses
-- =============================================================
INSERT INTO courses (id, course_code, course_name, department, semester, credits, faculty_id)
VALUES
  ('c1000000-0000-0000-0000-000000000001', 'CS501', 'Database Management Systems', 'CS', 5, 4, 'f1000000-0000-0000-0000-000000000001'),
  ('c1000000-0000-0000-0000-000000000002', 'CS502', 'Operating Systems', 'CS', 5, 4, 'f1000000-0000-0000-0000-000000000003'),
  ('c1000000-0000-0000-0000-000000000003', 'CS503', 'Computer Networks', 'CS', 5, 3, 'f1000000-0000-0000-0000-000000000001'),
  ('c1000000-0000-0000-0000-000000000004', 'IT601', 'Machine Learning', 'IT', 6, 4, 'f1000000-0000-0000-0000-000000000002'),
  ('c1000000-0000-0000-0000-000000000005', 'IT602', 'Cloud Computing', 'IT', 6, 3, 'f1000000-0000-0000-0000-000000000002')
ON CONFLICT DO NOTHING;

-- =============================================================
-- Enrollments
-- =============================================================
-- Arjun (CS, Sem 5) — enrolled in CS501, CS502, CS503
INSERT INTO enrollments (id, student_id, course_id, academic_year, status)
VALUES
  ('e1000000-0000-0000-0000-000000000001', 'a1000000-0000-0000-0000-000000000001', 'c1000000-0000-0000-0000-000000000001', '2024-25', 'active'),
  ('e1000000-0000-0000-0000-000000000002', 'a1000000-0000-0000-0000-000000000001', 'c1000000-0000-0000-0000-000000000002', '2024-25', 'active'),
  ('e1000000-0000-0000-0000-000000000003', 'a1000000-0000-0000-0000-000000000001', 'c1000000-0000-0000-0000-000000000003', '2024-25', 'active'),
  -- Priya (IT, Sem 6) — enrolled in IT601, IT602
  ('e1000000-0000-0000-0000-000000000004', 'a1000000-0000-0000-0000-000000000002', 'c1000000-0000-0000-0000-000000000004', '2024-25', 'active'),
  ('e1000000-0000-0000-0000-000000000005', 'a1000000-0000-0000-0000-000000000002', 'c1000000-0000-0000-0000-000000000005', '2024-25', 'active'),
  -- Ravi (CS, Sem 5) — enrolled in CS501, CS502, CS503
  ('e1000000-0000-0000-0000-000000000006', 'a1000000-0000-0000-0000-000000000003', 'c1000000-0000-0000-0000-000000000001', '2024-25', 'active'),
  ('e1000000-0000-0000-0000-000000000007', 'a1000000-0000-0000-0000-000000000003', 'c1000000-0000-0000-0000-000000000002', '2024-25', 'active'),
  ('e1000000-0000-0000-0000-000000000008', 'a1000000-0000-0000-0000-000000000003', 'c1000000-0000-0000-0000-000000000003', '2024-25', 'active')
ON CONFLICT DO NOTHING;

-- =============================================================
-- Grades
-- =============================================================
INSERT INTO grades (enrollment_id, internal_marks, external_marks, total, grade, exam_type, academic_year)
VALUES
  -- Arjun
  ('e1000000-0000-0000-0000-000000000001', 22, 45, 67, 'B+', 'external', '2024-25'),  -- DBMS
  ('e1000000-0000-0000-0000-000000000002', 28, 52, 80, 'A', 'external', '2024-25'),   -- OS
  ('e1000000-0000-0000-0000-000000000003', 25, 48, 73, 'A-', 'external', '2024-25'),  -- CN
  -- Priya
  ('e1000000-0000-0000-0000-000000000004', 30, 58, 88, 'A+', 'external', '2024-25'), -- ML
  ('e1000000-0000-0000-0000-000000000005', 27, 55, 82, 'A', 'external', '2024-25'),  -- Cloud
  -- Ravi
  ('e1000000-0000-0000-0000-000000000006', 29, 56, 85, 'A', 'external', '2024-25'),   -- DBMS
  ('e1000000-0000-0000-0000-000000000007', 26, 50, 76, 'A-', 'external', '2024-25'),  -- OS
  ('e1000000-0000-0000-0000-000000000008', 30, 55, 85, 'A', 'external', '2024-25');   -- CN

-- =============================================================
-- Attendance (Arjun has low attendance in DBMS — 68%)
-- =============================================================
INSERT INTO attendance (enrollment_id, total_classes, attended, status)
VALUES
  -- Arjun
  ('e1000000-0000-0000-0000-000000000001', 50, 34, 'shortage'),   -- DBMS: 68% — LOW!
  ('e1000000-0000-0000-0000-000000000002', 48, 42, 'regular'),    -- OS: 87.5%
  ('e1000000-0000-0000-0000-000000000003', 45, 38, 'regular'),    -- CN: 84.4%
  -- Priya
  ('e1000000-0000-0000-0000-000000000004', 52, 48, 'regular'),    -- ML: 92.3%
  ('e1000000-0000-0000-0000-000000000005', 50, 46, 'regular'),    -- Cloud: 92%
  -- Ravi
  ('e1000000-0000-0000-0000-000000000006', 50, 45, 'regular'),    -- DBMS: 90%
  ('e1000000-0000-0000-0000-000000000007', 48, 40, 'regular'),    -- OS: 83.3%
  ('e1000000-0000-0000-0000-000000000008', 45, 42, 'regular');    -- CN: 93.3%

-- =============================================================
-- Books
-- =============================================================
INSERT INTO books (id, isbn, title, author, category, total_copies, available_copies)
VALUES
  ('b1000000-0000-0000-0000-000000000001', '978-0-07-352332-3', 'Database System Concepts', 'Abraham Silberschatz', 'Computer Science', 5, 3),
  ('b1000000-0000-0000-0000-000000000002', '978-0-13-359162-0', 'Operating System Concepts', 'Abraham Silberschatz', 'Computer Science', 4, 4),
  ('b1000000-0000-0000-0000-000000000003', '978-0-13-285620-1', 'Computer Networking: A Top-Down Approach', 'James Kurose', 'Computer Science', 3, 2),
  ('b1000000-0000-0000-0000-000000000004', '978-0-07-115467-3', 'Introduction to Machine Learning', 'Ethem Alpaydin', 'Computer Science', 3, 3)
ON CONFLICT DO NOTHING;

-- =============================================================
-- Library Transactions (Arjun has an overdue book)
-- =============================================================
INSERT INTO library_transactions (student_id, book_id, issued_on, due_date, returned_on, fine_amount, status)
VALUES
  -- Arjun: overdue book
  ('a1000000-0000-0000-0000-000000000001', 'b1000000-0000-0000-0000-000000000001', '2025-03-01', '2025-03-15', NULL, 50.0, 'overdue'),
  -- Arjun: returned book (clean)
  ('a1000000-0000-0000-0000-000000000001', 'b1000000-0000-0000-0000-000000000003', '2025-02-10', '2025-02-24', '2025-02-22', 0.0, 'returned'),
  -- Priya: currently issued (not overdue)
  ('a1000000-0000-0000-0000-000000000002', 'b1000000-0000-0000-0000-000000000004', '2025-03-20', '2025-04-03', NULL, 0.0, 'issued'),
  -- Ravi: no active books (all returned)
  ('a1000000-0000-0000-0000-000000000003', 'b1000000-0000-0000-0000-000000000002', '2025-02-15', '2025-03-01', '2025-02-28', 0.0, 'returned');

-- =============================================================
-- Fees (Ravi has a pending fee of ₹12,000)
-- =============================================================
INSERT INTO fees (student_id, fee_type, amount, paid_amount, due_date, paid_on, status, semester)
VALUES
  -- Arjun: all paid
  ('a1000000-0000-0000-0000-000000000001', 'tuition', 75000, 75000, '2025-01-15', '2025-01-10', 'paid', 'Sem 5'),
  ('a1000000-0000-0000-0000-000000000001', 'exam', 2000, 2000, '2025-03-01', '2025-02-28', 'paid', 'Sem 5'),
  -- Priya: all paid
  ('a1000000-0000-0000-0000-000000000002', 'tuition', 75000, 75000, '2025-01-15', '2025-01-12', 'paid', 'Sem 6'),
  ('a1000000-0000-0000-0000-000000000002', 'exam', 2000, 2000, '2025-03-01', '2025-02-25', 'paid', 'Sem 6'),
  -- Ravi: pending ₹12,000
  ('a1000000-0000-0000-0000-000000000003', 'tuition', 75000, 63000, '2025-01-15', NULL, 'partial', 'Sem 5'),
  ('a1000000-0000-0000-0000-000000000003', 'exam', 2000, 2000, '2025-03-01', '2025-03-01', 'paid', 'Sem 5');

-- =============================================================
-- Scholarships
-- =============================================================
INSERT INTO scholarships (student_id, name, amount, status, awarded_on)
VALUES
  ('a1000000-0000-0000-0000-000000000002', 'Merit Scholarship', 25000, 'active', '2024-08-15'),
  ('a1000000-0000-0000-0000-000000000003', 'Need-Based Scholarship', 15000, 'active', '2024-09-01');

-- =============================================================
-- Placement Drives
-- =============================================================
INSERT INTO placement_drives (id, company_name, role, ctc, drive_date, application_deadline, min_cgpa, backlog_allowed, eligible_departments, status)
VALUES
  ('d1000000-0000-0000-0000-000000000001', 'TCS', 'Software Developer', 7.0, '2025-04-15', '2025-04-05', 7.0, 0, ARRAY['CS', 'IT', 'ENTC'], 'upcoming'),
  ('d1000000-0000-0000-0000-000000000002', 'Infosys', 'Systems Engineer', 5.5, '2025-04-20', '2025-04-10', 6.0, 1, ARRAY['CS', 'IT', 'MECH', 'ENTC'], 'upcoming'),
  ('d1000000-0000-0000-0000-000000000003', 'Google', 'SDE Intern', 15.0, '2025-05-10', '2025-04-25', 8.5, 0, ARRAY['CS', 'IT'], 'upcoming');

-- =============================================================
-- Placement Applications
-- =============================================================
INSERT INTO placement_applications (student_id, drive_id, applied_on, round_status, final_status)
VALUES
  -- Priya applied to TCS (eligible: CGPA 8.8 > 7.0)
  ('a1000000-0000-0000-0000-000000000002', 'd1000000-0000-0000-0000-000000000001', '2025-03-28', 'applied', 'in_progress'),
  -- Ravi applied to TCS (eligible: CGPA 8.4 > 7.0)
  ('a1000000-0000-0000-0000-000000000003', 'd1000000-0000-0000-0000-000000000001', '2025-03-28', 'applied', 'in_progress');

-- =============================================================
-- Notices
-- =============================================================
INSERT INTO notices (title, category, content, posted_by, posted_on, target_audience)
VALUES
  ('TCS Campus Drive - April 2025', 'placement', 'TCS is visiting our campus on April 15, 2025 for the role of Software Developer. CTC: 7 LPA. Minimum CGPA: 7.0. No active backlogs allowed. Eligible departments: CS, IT, ENTC. Apply before April 5, 2025.', 'f1000000-0000-0000-0000-000000000001', '2025-03-25', 'students'),
  ('Semester Exam Schedule - May 2025', 'academic', 'End semester examinations for Semester 5 and 6 will commence from May 5, 2025. Timetable will be published on the notice board by April 10.', 'f1000000-0000-0000-0000-000000000001', '2025-03-20', 'all'),
  ('Fee Payment Deadline Extended', 'finance', 'The deadline for Semester 5 tuition fee payment has been extended to April 30, 2025. Students with pending fees must clear their dues to be eligible for end semester exams.', 'f1000000-0000-0000-0000-000000000003', '2025-03-18', 'students'),
  ('Gudi Padwa Holiday', 'holiday', 'The college will remain closed on March 30, 2025 on account of Gudi Padwa. Classes will resume on March 31.', 'f1000000-0000-0000-0000-000000000001', '2025-03-26', 'all'),
  ('DBMS Syllabus Update', 'academic', 'Unit 4 of DBMS (CS501) has been updated to include NoSQL databases. Students should refer to the revised syllabus uploaded on the department website.', 'f1000000-0000-0000-0000-000000000003', '2025-03-15', 'CS');
