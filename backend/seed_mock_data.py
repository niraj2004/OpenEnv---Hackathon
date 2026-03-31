import os
import random
import uuid
import datetime
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

DB_URL = os.getenv("SUPABASE_DB_URL")
if not DB_URL:
    print("Error: SUPABASE_DB_URL not found in .env")
    exit(1)

engine = create_engine(DB_URL)

FIRST_NAMES = ["Aarav", "Vivaan", "Aditya", "Vihaan", "Arjun", "Sai", "Ayaan", "Krishna", "Ishaan", "Shaurya", "Atharv", "Ananya", "Diya", "Aditi", "Isha", "Riya", "Sneha", "Kavya", "Nisha", "Pooja", "Rahul", "Rohan", "Vikram", "Neha", "Shruti", "Megha", "Priya", "Karan", "Siddharth", "Tara", "Rishi", "Varun", "Tanvi", "Swati", "Amrita", "Gaurav", "Manish", "Deepak", "Akash", "Ritu"]
LAST_NAMES = ["Sharma", "Verma", "Gupta", "Malhotra", "Singh", "Patel", "Reddy", "Rao", "Kumar", "Chauhan", "Desai", "Joshi", "Kapoor", "Khan", "Iyer", "Nair", "Das", "Bose", "Sengupta", "Banerjee", "Mehta", "Chawla", "Bhatia"]
COMPANIES = ["Amazon", "Microsoft", "Google", "TCS", "Infosys", "Wipro", "Accenture", "IBM", "Capgemini", "Cognizant", "Deloitte", "L&T", "Reliance", "Tata Motors"]
BOOK_TITLES = ["Introduction to Algorithms", "Clean Code", "Design Patterns", "Artificial Intelligence", "Computer Networks", "Database Management", "Machine Learning", "Cloud Computing", "Software Engineering", "Data Structures"]

DEPARTMENTS = ["CS", "IT", "ENTC", "MECH", "CIVIL"]
SECTIONS = ["A", "B", "C"]
COURSES = {
    "CS": [("CS101", "Intro to Programming", 1), ("CS201", "Data Structures", 3), ("CS301", "Algorithms", 5), ("CS401", "AI", 7)],
    "IT": [("IT101", "Web Dev", 1), ("IT201", "Databases", 3), ("IT301", "Networks", 5), ("IT401", "Cloud Computing", 7)],
    "ENTC": [("EC101", "Basic Electronics", 1), ("EC201", "Signals", 3), ("EC301", "Microprocessors", 5), ("EC401", "VLSI", 7)],
    "MECH": [("ME101", "Mechanics", 1), ("ME201", "Thermodynamics", 3), ("ME301", "Fluid Mech", 5), ("ME401", "Robotics", 7)],
    "CIVIL": [("CE101", "Surveying", 1), ("CE201", "Structures", 3), ("CE301", "Soil Mech", 5), ("CE401", "Transport", 7)]
}

def generate_full_mock_data(num_students=75, num_books=20, num_drives=15):
    print(f"Generating full bulk data for {num_students} students...")
    students_data = []
    parents_data = []
    courses_data = {}
    enrollments_data = []
    grades_data = []
    attendance_data = []
    fees_data = []
    scholarships_data = []
    
    books_data = []
    library_tx_data = []
    
    drives_data = []
    placement_apps_data = []

    # 1. Generate Placement Drives
    for _ in range(num_drives):
        d_id = str(uuid.uuid4())
        company = random.choice(COMPANIES)
        ctc = round(random.uniform(4.0, 20.0), 1)
        min_cgpa = round(random.uniform(6.0, 8.5), 1)
        backlog_allowed = random.choice([0, 0, 0, 1]) # Mostly 0
        role = "Software Developer" if company in ["Amazon", "Microsoft", "Google"] else "Systems Engineer"
        
        # Drive status logic
        drive_date = datetime.date.today() + datetime.timedelta(days=random.randint(-30, 60))
        deadline = drive_date - datetime.timedelta(days=10)
        status = 'completed' if drive_date < datetime.date.today() else 'upcoming'
        
        # Eligible departments array mapping
        el_depts_str = '{"CS", "IT"}' if company in ["Amazon", "Microsoft"] else '{"CS", "IT", "ENTC", "MECH"}'
        
        drives_data.append({
            "id": d_id, "company": company, "role": role, "ctc": ctc, "drive_date": drive_date, 
            "deadline": deadline, "min_cgpa": min_cgpa, "backlogs": backlog_allowed, 
            "status": status, "el_depts_str": el_depts_str
        })
        
    # 2. Generate Books
    for i in range(num_books):
        b_id = str(uuid.uuid4())
        isbn = f"978-0-{random.randint(10,99)}-{random.randint(10000,99999)}-{random.randint(0,9)}"
        title = random.choice(BOOK_TITLES)
        total_c = random.randint(2, 10)
        books_data.append({
            "id": b_id, "isbn": isbn, "title": title, "author": f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}",
            "category": "Computer Science", "total": total_c, "available": total_c
        })

    # 3. Generate Students & cascades
    for i in range(num_students):
        fn = random.choice(FIRST_NAMES)
        ln = random.choice(LAST_NAMES)
        name = f"{fn} {ln}"
        email = f"{fn.lower()}.{ln.lower()}{random.randint(10,999)}@college.edu"
        dept = random.choice(DEPARTMENTS)
        year = random.randint(1, 4)
        sem = year * 2 - random.randint(0, 1)
        sec = random.choice(SECTIONS)
        cgpa = round(random.uniform(5.5, 9.8), 2)
        roll = f"{dept}{2025-year}{random.randint(1000,9999)}"
        phone = f"9{random.randint(100000000, 999999999)}"
        s_id = str(uuid.uuid4())
        
        students_data.append({
            "id": s_id, "roll": roll, "name": name, "email": email, "phone": phone,
            "dept": dept, "year": year, "sem": sem, "sec": sec, "cgpa": cgpa
        })

        # PARENTS
        p_id = str(uuid.uuid4())
        p_fn = random.choice(FIRST_NAMES)
        p_name = f"{p_fn} {ln}"
        p_email = f"{p_fn.lower()}.{ln.lower()}{random.randint(10,999)}@gmail.com"
        parents_data.append({
            "id": p_id, "name": p_name, "email": p_email, "phone": f"9{random.randint(100000000, 999999999)}",
            "linked_id": s_id, "relation": random.choice(["father", "mother"])
        })

        # COURSES & ENROLLMENTS
        for c_code, c_name, c_sem in COURSES[dept]:
            if sem >= c_sem:
                if c_code not in courses_data:
                    courses_data[c_code] = {"id": str(uuid.uuid4()), "code": c_code, "name": c_name, "dept": dept, "sem": c_sem, "credits": 4}
                
                e_id = str(uuid.uuid4())
                enrollments_data.append({"id": e_id, "s_id": s_id, "code": c_code, "ay": "2024-25"})
                
                int_m = random.randint(15, 30)
                ext_m = random.randint(35, 70)
                tot = int_m + ext_m
                grade = 'A' if tot >= 85 else 'B' if tot >= 70 else 'C' if tot >= 50 else 'F'
                grades_data.append({"e_id": e_id, "int_m": int_m, "ext_m": ext_m, "tot": tot, "grade": grade, "exam_type": "external", "ay": "2024-25"})
                
                tot_c = random.randint(40, 50)
                att_c = random.randint(20, tot_c)
                status = 'shortage' if (att_c/tot_c) < 0.75 else 'regular'
                attendance_data.append({"e_id": e_id, "tot": tot_c, "att": att_c, "status": status})

        # FEES
        tuition = 75000.0 if year > 1 else 90000.0
        paid = tuition if random.random() > 0.3 else random.choice([tuition/2, 0])
        f_status = 'paid' if paid == tuition else 'partial' if paid > 0 else 'pending'
        fees_data.append({"s_id": s_id, "type": "tuition", "amt": tuition, "paid": paid, "status": f_status, "sem": f"Sem {sem}"})

        # SCHOLARSHIPS (If cgpa > 9.0)
        if cgpa >= 9.0:
            scholarships_data.append({
                "s_id": s_id, "name": "Merit Excellence Scholarship", "amount": 25000.0,
                "status": "active", "awarded_on": "2024-08-01"
            })

        # LIBRARY ACTIONS (Randomly 30% chance for a student to have issued a book)
        if random.random() < 0.3:
            book = random.choice(books_data)
            book["available"] = max(0, book["available"] - 1)
            
            issued_on = datetime.date.today() - datetime.timedelta(days=random.randint(5, 30))
            due_date = issued_on + datetime.timedelta(days=14)
            
            # 50% returned, 50% not
            is_returned = random.choice([True, False])
            returned_on = None
            status = 'issued'
            
            if is_returned:
                returned_on = issued_on + datetime.timedelta(days=random.randint(5, 20))
                status = 'returned'
            elif datetime.date.today() > due_date:
                status = 'overdue'

            library_tx_data.append({
                "s_id": s_id, "b_id": book["id"], "issued": issued_on, "due": due_date,
                "returned": returned_on, "fine": 50.0 if status == 'overdue' else 0.0, "status": status
            })

        # PLACEMENTS (Only final year students: year=4)
        if year == 4:
            for d in drives_data:
                # Basic mock check if student applied
                if cgpa >= d["min_cgpa"] and dept in ["CS", "IT", "ENTC"] and random.random() < 0.6:
                    applied_on = d["deadline"] - datetime.timedelta(days=random.randint(1, 5))
                    round_status = random.choice(['shortlisted', 'interview', 'rejected'])
                    final_status = 'in_progress'
                    if d["status"] == 'completed':
                        final_status = random.choice(['selected', 'not_selected'])
                        round_status = 'interview' if final_status == 'selected' else 'rejected'
                    
                    placement_apps_data.append({
                        "s_id": s_id, "d_id": d["id"], "applied": applied_on,
                        "round_status": round_status, "final_status": final_status
                    })

    with engine.begin() as conn:
        print("Fetching existing courses...")
        existing_courses = conn.execute(text("SELECT course_code, id FROM courses")).fetchall()
        course_map = {row[0]: str(row[1]) for row in existing_courses}

        # Ensure all courses are in course_map, if not, generate a new ID
        new_courses_to_insert = []
        for course in courses_data.values():
            c_code = course["code"]
            if c_code not in course_map:
                c_id = str(uuid.uuid4())
                course_map[c_code] = c_id
                new_courses_to_insert.append({
                    "id": c_id, "code": c_code, "name": course["name"], "dept": course["dept"], "sem": course["sem"], "credits": course["credits"]
                })

        # Now fix actual_c_id in all enrollments
        for e in enrollments_data:
            e["actual_c_id"] = course_map[e["code"]]
            del e["code"]  # Remove the temporary key

        print("Inserting 1/8: students...")
        conn.execute(
            text("INSERT INTO students (id, roll_number, name, email, phone, department, year, semester, section, cgpa) VALUES (:id, :roll, :name, :email, :phone, :dept, :year, :sem, :sec, :cgpa) ON CONFLICT DO NOTHING"),
            students_data
        )
        
        print(f"Inserting 2/8: {len(parents_data)} parents...")
        conn.execute(
            text("INSERT INTO parents (id, name, email, phone, linked_student_id, relation) VALUES (:id, :name, :email, :phone, :linked_id, :relation) ON CONFLICT DO NOTHING"),
            parents_data
        )

        print(f"Inserting 3/8: {len(new_courses_to_insert)} new courses...")
        if new_courses_to_insert:
            conn.execute(
                text("INSERT INTO courses (id, course_code, course_name, department, semester, credits) VALUES (:id, :code, :name, :dept, :sem, :credits) ON CONFLICT (course_code) DO NOTHING"),
                new_courses_to_insert
            )
        
        print(f"Inserting 4/8: {len(enrollments_data)} enrollments, grades, attendance, fees...")
        conn.execute(text("INSERT INTO enrollments (id, student_id, course_id, academic_year) VALUES (:id, :s_id, :actual_c_id, :ay)"), enrollments_data)
        conn.execute(text("INSERT INTO grades (enrollment_id, internal_marks, external_marks, total, grade, exam_type, academic_year) VALUES (:e_id, :int_m, :ext_m, :tot, :grade, :exam_type, :ay)"), grades_data)
        conn.execute(text("INSERT INTO attendance (enrollment_id, total_classes, attended, status) VALUES (:e_id, :tot, :att, :status)"), attendance_data)
        conn.execute(text("INSERT INTO fees (student_id, fee_type, amount, paid_amount, status, semester) VALUES (:s_id, :type, :amt, :paid, :status, :sem)"), fees_data)
        
        print(f"Inserting 5/8: {len(scholarships_data)} scholarships...")
        if scholarships_data:
            conn.execute(text("INSERT INTO scholarships (student_id, name, amount, status, awarded_on) VALUES (:s_id, :name, :amount, :status, :awarded_on)"), scholarships_data)
        
        print(f"Inserting 6/8: {len(books_data)} books and {len(library_tx_data)} library tx...")
        conn.execute(text("INSERT INTO books (id, isbn, title, author, category, total_copies, available_copies) VALUES (:id, :isbn, :title, :author, :category, :total, :available) ON CONFLICT DO NOTHING"), books_data)
        if library_tx_data:
            conn.execute(text("INSERT INTO library_transactions (student_id, book_id, issued_on, due_date, returned_on, fine_amount, status) VALUES (:s_id, :b_id, :issued, :due, :returned, :fine, :status)"), library_tx_data)
        
        print(f"Inserting 7/8: {len(drives_data)} placement drives...")
        for d in drives_data:
            conn.execute(text("INSERT INTO placement_drives (id, company_name, role, ctc, drive_date, application_deadline, min_cgpa, backlog_allowed, eligible_departments, status) VALUES (:id, :company, :role, :ctc, :drive_date, :deadline, :min_cgpa, :backlogs, :el_depts_str, :status)"), d)
            
        print(f"Inserting 8/8: {len(placement_apps_data)} placement apps...")
        if placement_apps_data:
            conn.execute(text("INSERT INTO placement_applications (student_id, drive_id, applied_on, round_status, final_status) VALUES (:s_id, :d_id, :applied, :round_status, :final_status)"), placement_apps_data)
        
    print(f"✅ Generated comprehensive mock data successfully in bulk!")

if __name__ == "__main__":
    generate_full_mock_data(75)
