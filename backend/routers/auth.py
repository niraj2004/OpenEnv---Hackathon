import os
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from supabase import create_client

router = APIRouter()


class LoginRequest(BaseModel):
    email: str
    password: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: dict


@router.post("/login", response_model=LoginResponse)
async def login(request: LoginRequest):
    """Authenticate user via Supabase Auth and return JWT."""
    try:
        supabase = create_client(
            os.getenv("SUPABASE_URL"),
            os.getenv("SUPABASE_ANON_KEY"),
        )

        response = supabase.auth.sign_in_with_password(
            {"email": request.email, "password": request.password}
        )

        session = response.session
        user = response.user

        if not session:
            raise HTTPException(status_code=401, detail="Authentication failed")

        return LoginResponse(
            access_token=session.access_token,
            user={
                "id": user.id,
                "email": user.email,
                "role": user.app_metadata.get("role", "student"),
                "app_metadata": user.app_metadata,
            },
        )

    except Exception as e:
        raise HTTPException(status_code=401, detail=f"Login failed: {str(e)}")
