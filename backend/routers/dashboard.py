import os
from fastapi import APIRouter, Request
from sqlalchemy import create_engine, text

router = APIRouter()

engine = None


def get_db_engine():
    global engine
    if engine is None:
        engine = create_engine(os.getenv("SUPABASE_DB_URL"))
    return engine


@router.get("/stats")
async def get_dashboard_stats(request: Request):
    """
    Returns role-scoped dashboard statistics.
    Each role gets different stat cards pre-fetched on login.
    """
    user = request.state.user
    role = user["role"]
    db = get_db_engine()

    stats = {}

    with db.connect() as conn:
        if role == "student":
            student_id = user["student_id"]

            # CGPA
            result = conn.execute(
                text("SELECT cgpa FROM students WHERE id = :sid"),
                {"sid": student_id},
            )
            row = result.fetchone()
            stats["cgpa"] = row[0] if row else 0.0

            # Attendance average
            result = conn.execute(
                text("""
                    SELECT COALESCE(AVG(a.percentage), 0)
                    FROM attendance a
                    JOIN enrollments e ON a.enrollment_id = e.id
                    WHERE e.student_id = :sid
                """),
                {"sid": student_id},
            )
            row = result.fetchone()
            stats["avg_attendance"] = round(row[0], 1) if row else 0.0

            # Pending fees
            result = conn.execute(
                text("""
                    SELECT COALESCE(SUM(amount - paid_amount), 0)
                    FROM fees
                    WHERE student_id = :sid AND status != 'paid'
                """),
                {"sid": student_id},
            )
            row = result.fetchone()
            stats["pending_fees"] = row[0] if row else 0.0

            # Library dues
            result = conn.execute(
                text("""
                    SELECT COUNT(*)
                    FROM library_transactions
                    WHERE student_id = :sid AND status = 'issued'
                """),
                {"sid": student_id},
            )
            row = result.fetchone()
            stats["books_issued"] = row[0] if row else 0

        elif role == "faculty":
            department = user["department"]

            # Class strength
            result = conn.execute(
                text("SELECT COUNT(*) FROM students WHERE department = :dept AND status = 'active'"),
                {"dept": department},
            )
            row = result.fetchone()
            stats["class_strength"] = row[0] if row else 0

            # Average CGPA
            result = conn.execute(
                text("SELECT COALESCE(AVG(cgpa), 0) FROM students WHERE department = :dept"),
                {"dept": department},
            )
            row = result.fetchone()
            stats["avg_cgpa"] = round(row[0], 2) if row else 0.0

            # Attendance defaulters (below 75%)
            result = conn.execute(
                text("""
                    SELECT COUNT(DISTINCT e.student_id)
                    FROM attendance a
                    JOIN enrollments e ON a.enrollment_id = e.id
                    JOIN students s ON e.student_id = s.id
                    WHERE s.department = :dept AND a.percentage < 75
                """),
                {"dept": department},
            )
            row = result.fetchone()
            stats["defaulter_count"] = row[0] if row else 0

        elif role == "admin":
            # Total students
            result = conn.execute(text("SELECT COUNT(*) FROM students WHERE status = 'active'"))
            row = result.fetchone()
            stats["total_students"] = row[0] if row else 0

            # Total fee collected
            result = conn.execute(
                text("SELECT COALESCE(SUM(paid_amount), 0) FROM fees")
            )
            row = result.fetchone()
            stats["total_fee_collected"] = row[0] if row else 0.0

            # Placement stats
            result = conn.execute(
                text("SELECT COUNT(*) FROM placement_applications WHERE final_status = 'selected'")
            )
            row = result.fetchone()
            stats["students_placed"] = row[0] if row else 0

        elif role == "parent":
            linked_id = user["linked_student_id"]

            # Child's CGPA
            result = conn.execute(
                text("SELECT cgpa, name FROM students WHERE id = :sid"),
                {"sid": linked_id},
            )
            row = result.fetchone()
            stats["child_cgpa"] = row[0] if row else 0.0
            stats["child_name"] = row[1] if row else "Unknown"

            # Child's attendance
            result = conn.execute(
                text("""
                    SELECT COALESCE(AVG(a.percentage), 0)
                    FROM attendance a
                    JOIN enrollments e ON a.enrollment_id = e.id
                    WHERE e.student_id = :sid
                """),
                {"sid": linked_id},
            )
            row = result.fetchone()
            stats["child_attendance"] = round(row[0], 1) if row else 0.0

            # Pending fees
            result = conn.execute(
                text("""
                    SELECT COALESCE(SUM(amount - paid_amount), 0)
                    FROM fees
                    WHERE student_id = :sid AND status != 'paid'
                """),
                {"sid": linked_id},
            )
            row = result.fetchone()
            stats["child_pending_fees"] = row[0] if row else 0.0

    return {"role": role, "stats": stats}
