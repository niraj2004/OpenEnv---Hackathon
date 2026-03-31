import os
import uuid
from fastapi import APIRouter, Request, UploadFile, File, HTTPException
from sqlalchemy import create_engine, text
from supabase import create_client
from services.ingestion import ingest_document

router = APIRouter()


@router.post("/upload")
async def upload_document(
    request: Request,
    file: UploadFile = File(...),
    title: str = "",
    category: str = "general",
    target_audience: str = "all",
):
    """
    Upload a PDF document (notices, circulars, syllabi).
    - Saves file to Supabase Storage
    - Creates a record in the notices table
    - Triggers background ingestion (chunk → embed → pgvector)
    """
    user = request.state.user

    # Only faculty and admin can upload
    if user["role"] not in ("faculty", "admin"):
        raise HTTPException(status_code=403, detail="Only faculty and admin can upload documents")

    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")

    try:
        # Read file content
        content = await file.read()
        file_id = str(uuid.uuid4())
        storage_path = f"notices/{file_id}_{file.filename}"

        # Upload to Supabase Storage
        supabase = create_client(
            os.getenv("SUPABASE_URL"),
            os.getenv("SUPABASE_SERVICE_ROLE_KEY"),
        )
        supabase.storage.from_("documents").upload(
            path=storage_path,
            file=content,
            file_options={"content-type": "application/pdf"},
        )

        file_url = f"{os.getenv('SUPABASE_URL')}/storage/v1/object/public/documents/{storage_path}"

        # Insert notice record
        engine = create_engine(os.getenv("SUPABASE_DB_URL"))
        with engine.connect() as conn:
            conn.execute(
                text("""
                    INSERT INTO notices (title, category, file_url, posted_by, target_audience)
                    VALUES (:title, :category, :file_url, :posted_by, :audience)
                """),
                {
                    "title": title or file.filename,
                    "category": category,
                    "file_url": file_url,
                    "posted_by": user["id"],
                    "audience": target_audience,
                },
            )
            conn.commit()

        # Trigger ingestion pipeline (chunk → embed → store in pgvector)
        ingest_document(
            file_content=content,
            filename=file.filename,
            metadata={
                "doc_type": category,
                "audience": target_audience,
                "department": user.get("department", "all"),
                "posted_on": str(uuid.uuid4()),  # will be replaced with actual date
            },
        )

        return {
            "message": "Document uploaded and ingested successfully",
            "file_url": file_url,
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")


@router.get("/notices")
async def get_notices(request: Request):
    """Returns notices filtered by the user's role and department."""
    user = request.state.user
    engine = create_engine(os.getenv("SUPABASE_DB_URL"))

    with engine.connect() as conn:
        if user["role"] == "admin":
            result = conn.execute(
                text("SELECT * FROM notices ORDER BY posted_on DESC LIMIT 20")
            )
        elif user["role"] == "faculty":
            result = conn.execute(
                text("""
                    SELECT * FROM notices
                    WHERE target_audience IN ('all', :dept, 'faculty')
                    ORDER BY posted_on DESC LIMIT 20
                """),
                {"dept": user["department"]},
            )
        elif user["role"] in ("student", "parent"):
            result = conn.execute(
                text("""
                    SELECT * FROM notices
                    WHERE target_audience IN ('all', :dept, 'students')
                    ORDER BY posted_on DESC LIMIT 20
                """),
                {"dept": user.get("department", "all")},
            )
        else:
            result = conn.execute(
                text("SELECT * FROM notices WHERE target_audience = 'all' ORDER BY posted_on DESC LIMIT 20")
            )

        notices = [dict(row._mapping) for row in result]

    return {"notices": notices}
