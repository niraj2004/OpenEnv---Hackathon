import os
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse
from supabase import create_client


# Routes that don't require authentication
PUBLIC_ROUTES = ["/auth/login", "/health", "/docs", "/openapi.json"]

# Supabase client singleton
_supabase = None


def get_supabase():
    global _supabase
    if _supabase is None:
        _supabase = create_client(
            os.getenv("SUPABASE_URL"),
            os.getenv("SUPABASE_SERVICE_ROLE_KEY"),
        )
    return _supabase


class AuthMiddleware(BaseHTTPMiddleware):
    """Validates JWT via Supabase Auth API and extracts user context."""

    async def dispatch(self, request: Request, call_next):
        # Skip auth for public routes and OPTIONS (CORS preflight)
        if request.method == "OPTIONS":
            return await call_next(request)

        path = request.url.path
        if any(path.startswith(route) for route in PUBLIC_ROUTES):
            return await call_next(request)

        # Extract token
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return JSONResponse(
                status_code=401,
                content={"detail": "Missing or invalid Authorization header"},
            )

        token = auth_header.split("Bearer ")[1]

        try:
            # Use Supabase Admin API to verify the token and get user data
            supabase = get_supabase()
            user_response = supabase.auth.get_user(token)
            user = user_response.user

            if not user:
                return JSONResponse(
                    status_code=401,
                    content={"detail": "Invalid or expired token"},
                )

            # Extract user context from Supabase user object
            app_metadata = user.app_metadata or {}

            request.state.user = {
                "id": user.id,
                "email": user.email,
                "role": app_metadata.get("role", "student"),
                "department": app_metadata.get("department"),
                "year": app_metadata.get("year"),
                "student_id": app_metadata.get("student_id"),
                "faculty_id": app_metadata.get("faculty_id"),
                "linked_student_id": app_metadata.get("linked_student_id"),
            }

            print(f"✅ Auth OK: {user.email} | Role: {app_metadata.get('role', 'student')}")

        except Exception as e:
            print(f"🚨 AUTH ERROR: {str(e)}")
            return JSONResponse(
                status_code=401,
                content={"detail": f"Authentication failed: {str(e)}"},
            )

        return await call_next(request)
