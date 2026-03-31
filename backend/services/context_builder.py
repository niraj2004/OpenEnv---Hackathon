def build_user_context(user: dict) -> dict:
    """
    Builds a context dictionary from JWT claims for query scoping.
    This context is passed to both the SQL and RAG engines to enforce
    role-based data access at the retrieval layer.
    """
    role = user.get("role", "student")
    context = {
        "role": role,
        "user_id": user.get("id"),
    }

    if role == "student":
        context["student_id"] = user.get("student_id")
        context["department"] = user.get("department")
        context["year"] = user.get("year")
        context["scope_description"] = (
            f"You are answering queries for a student (ID: {user.get('student_id')}) "
            f"in the {user.get('department')} department, year {user.get('year')}. "
            f"Only return data belonging to this specific student. "
            f"Never reveal other students' data."
        )

    elif role == "faculty":
        context["department"] = user.get("department")
        context["faculty_id"] = user.get("faculty_id")
        context["scope_description"] = (
            f"You are answering queries for a faculty member (faculty_id: {user.get('faculty_id')}) "
            f"in the {user.get('department')} department. "
            f"When they say 'my details' or 'my profile', query the faculty table WHERE id = '{user.get('faculty_id')}'. "
            f"They can access aggregated data for students in their department only. "
            f"They cannot access fee/finance details or other departments' data."
        )

    elif role == "admin":
        context["scope_description"] = (
            "You are answering queries for an admin with full access to all data. "
            "No restrictions apply. You can query any department, any student, any data domain."
        )

    elif role == "parent":
        context["linked_student_id"] = user.get("linked_student_id")
        context["scope_description"] = (
            f"You are answering queries for a parent. "
            f"Only return data for their linked child (student ID: {user.get('linked_student_id')}). "
            f"They can see attendance, grades, fees, library status, and general notices. "
            f"They cannot see placement data or other students' information."
        )

    return context
