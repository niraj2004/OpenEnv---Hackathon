# AI Virtual Assistant for Academic, Faculty & Student Information Intelligence
### Product Requirements Document (PRD) — v1.0
**Problem Statement:** AI-HACK-20 | **Status:** Draft — Hackathon Phase

---

## Table of Contents
1. [Product Overview](#1-product-overview)
2. [Goals and Success Metrics](#2-goals-and-success-metrics)
3. [User Personas](#3-user-personas)
4. [Features and Requirements](#4-features-and-requirements)
5. [Data Domains](#5-data-domains)
6. [Database Schema](#6-database-schema)
7. [Technology Stack](#7-technology-stack)
8. [System Architecture](#8-system-architecture)
9. [User Flows](#9-user-flows)
10. [Non-Functional Requirements](#10-non-functional-requirements)
11. [Out of Scope](#11-out-of-scope-hackathon-version)
12. [Future Roadmap](#12-future-roadmap)

---

## 1. Product Overview

Educational institutions generate vast amounts of structured and unstructured data, yet information retrieval remains a manual, high-friction process. Students, faculty, and staff navigate fragmented silos — ranging from legacy web portals and PDF notices to physical registers — to find critical details.

This project proposes an AI-driven academic intelligence agent that serves as a single, conversational interface for all academic and administrative queries. It integrates with institutional databases, document repositories, and information systems to deliver verified, context-aware, and role-scoped responses in natural language — including multilingual support.

### 1.1 Problem Statement

The information-searching tax in academic institutions consumes valuable time for students, faculty, and administrators. Key pain points include:

- Students calling the library or admin office to check routine information
- Faculty spending time answering repetitive queries instead of teaching
- Admins manually compiling reports that could be generated instantly
- Parents unable to access their child's academic progress without visiting campus
- Critical notices buried in PDFs and not discoverable by the people who need them

### 1.2 Proposed Solution

A role-based AI assistant that understands natural language queries and responds with verified, structured answers drawn from the institution's actual data — covering academics, attendance, library, finance, placements, and notices.

**Core value proposition:**
- Single conversational interface replacing 6+ fragmented portals
- Role-based access — students, faculty, admin, parents each see only their data
- Dual AI pipeline — SQL for structured data, RAG for documents and notices
- Multilingual support — English, Hindi, Marathi (extensible to more)
- Proactive intelligence — attendance warnings, due-date reminders, eligibility checks

---

## 2. Goals and Success Metrics

### 2.1 Primary Goals

- Reduce routine administrative query volume by providing instant self-service answers
- Provide a single source of truth for all academic and institutional information
- Ensure verified, role-scoped responses — no user sees data outside their permission boundary
- Support multilingual queries to serve diverse student bodies and visiting parents
- Demonstrate real-time synthesis across structured databases and unstructured documents

### 2.2 Success Metrics

| Metric | Target |
|--------|--------|
| Query response time | < 3s for structured queries, < 5s for RAG |
| Role-scoped accuracy | 100% — no cross-role data leakage |
| Structured query coverage | Handles all 6 data domains via SQL chain |
| Document retrieval relevance | Top-3 retrieved chunks contain correct answer |
| Multilingual support | English, Hindi, Marathi at minimum |
| Demo query success rate | All prepared demo queries return correct answers |

---

## 3. User Personas

The system supports four distinct user roles, each with different access scopes, use patterns, and interface needs.

### 3.1 Student

| Attribute | Details |
|-----------|---------|
| Primary goal | Get quick answers about their own academic status |
| Query style | Conversational, natural language, often multilingual |
| Access scope | Own grades, attendance, fees, library, timetable, notices |
| Cannot access | Other students' data, faculty records, department metrics |
| Interface | Full free-form chat with suggested query chips |
| Sample queries | "What is my CGPA?", "Any library books due?", "Am I eligible for TCS drive?" |

### 3.2 Faculty

| Attribute | Details |
|-----------|---------|
| Primary goal | Access department-level academic metrics and class data |
| Query style | Analytical, report-oriented |
| Access scope | Their department's students, class strength, attendance, marks |
| Cannot access | Other departments' data, student fee/finance records |
| Interface | Full free-form chat plus notice/document upload capability |
| Sample queries | "Who has attendance below 75%?", "Average score in DBMS internal exam?" |

### 3.3 Admin / Staff

| Attribute | Details |
|-----------|---------|
| Primary goal | Institution-wide reporting, compliance, and data management |
| Query style | Aggregate, cross-department, metric-heavy |
| Access scope | Full access — all students, all departments, all data domains |
| Cannot access | No restrictions — superuser role |
| Interface | Full free-form chat with export functionality |
| Sample queries | "Total fee collection this semester?", "Which dept has most backlogs?" |

### 3.4 Parent / Guardian

| Attribute | Details |
|-----------|---------|
| Primary goal | Check their child's academic progress and dues |
| Query style | Simple, often multilingual (Hindi/Marathi) |
| Access scope | One linked student only — attendance, grades, fees, library, notices |
| Cannot access | Placement data, other students, faculty data, department metrics |
| Interface | Guided query buttons plus optional free-form chat |
| Sample queries | "How is my child's attendance?", "Any pending fees?", "Upcoming exam schedule?" |

### 3.5 Role-Based Access Matrix

| Data / Feature | Student | Faculty | Admin | Parent |
|----------------|---------|---------|-------|--------|
| Own grades & results | Own only | No | Full | Child only |
| Own attendance | Own only | Their classes | Full | Child only |
| Fee status | Own only | No | Full | Child only |
| Timetable / schedule | Yes | Yes | Full | Yes |
| Class-wise strength | No | Their dept. | Full | No |
| Department performance | No | Their dept. | Full | No |
| All students data | No | No | Full | No |
| Library (books, fines) | Own only | No | Full | Child only |
| Placement drives | Yes (eligibility) | No | Full | No |
| Notices & circulars | Scoped | Yes + upload | Full | General only |

---

## 4. Features and Requirements

### 4.1 Authentication and Access Control

- Email and password login via Supabase Auth
- JWT token issued on login containing: `role`, `department`, `year`, `student_id` (or `linked_student_id` for parents)
- FastAPI middleware validates JWT on every API request before it reaches any route handler
- Role-based query scoping enforced at the **data retrieval layer** — not the LLM layer
- Session expiry and secure logout
- Supabase Row Level Security (RLS) as an additional database-level safeguard

**JWT payload structure:**
```json
{
  "sub": "uuid",
  "role": "student | faculty | admin | parent",
  "department": "CS | IT | MECH | all",
  "year": 3,
  "student_id": "uuid",
  "linked_student_id": "uuid"
}
```

### 4.2 Role-Based Dashboards

- **Student dashboard:** Quick stat cards for CGPA, attendance %, pending fees, library dues
- **Faculty dashboard:** Department cards for class strength, average marks, defaulter count
- **Admin dashboard:** Institution-wide metrics — total enrollment, fee collection, placement stats
- **Parent dashboard:** Guided query interface with child's key metrics on load
- All dashboards include the central chat interface below the stat cards
- Suggested query chips dynamically generated based on user's current data state

### 4.3 Conversational AI Chat Interface

- Natural language query input in any supported language
- Suggested query chips dynamically generated based on user's current data state
- Structured response display — plain text, tables, and info cards as appropriate
- Chat history retained within session
- Source attribution — responses indicate whether answer came from database or document

### 4.4 Structured Data Query (Text-to-SQL)

- LlamaIndex `NLSQLTableQueryEngine` converts natural language to SQL
- Covers all 5 structured domains: academics, attendance, library, finance, placements
- Queries automatically scoped by user identity from JWT claims
- Supports aggregate queries for faculty and admin (counts, averages, rankings)
- Returns human-readable answers, not raw SQL results

**Example:**
```
User query: "What is my attendance in DBMS?"
Generated SQL: SELECT a.percentage FROM attendance a
               JOIN enrollments e ON a.enrollment_id = e.id
               JOIN courses c ON e.course_id = c.id
               WHERE e.student_id = '{student_id}'
               AND c.course_name ILIKE '%DBMS%'
```

### 4.5 Document Intelligence (RAG Pipeline)

- Notices, circulars, syllabi, placement JDs, and holiday calendars ingested as PDFs
- Documents chunked using LlamaIndex `SentenceSplitter` (300–500 words per chunk, 50-word overlap)
- Each chunk embedded using **Google text-embedding-004** and stored in pgvector
- Metadata attached per chunk: `doc_type`, `audience`, `department`, `year`, `posted_on`
- Query-time metadata filtering ensures users only retrieve permitted documents
- Faculty and admin can upload new documents via dashboard — ingestion runs automatically in background

**Chunk structure:**
```json
{
  "chunk_id": "notice_tcs_001_chunk_2",
  "text": "Students applying for TCS must have a minimum CGPA of 7.0...",
  "embedding": [0.032, -0.18, 0.74, "..."],
  "metadata": {
    "doc_type": "placement_jd",
    "company": "TCS",
    "audience": "students",
    "department": ["CS", "IT", "ENTC"],
    "year": [3, 4],
    "posted_on": "2024-03-28"
  }
}
```

### 4.6 Intelligent Query Routing

- LlamaIndex `RouterQueryEngine` automatically classifies each query
- Structured queries (grades, fees, attendance) → SQL engine
- Document queries (notices, circulars, syllabus) → RAG engine
- Complex queries (e.g., eligibility check + fee status) → both engines simultaneously
- Responses from both engines synthesized into one coherent answer by the LLM

**Router setup (LlamaIndex):**
```python
from llama_index.core.query_engine import RouterQueryEngine
from llama_index.core.selectors import LLMSingleSelector

query_engine = RouterQueryEngine(
    selector=LLMSingleSelector.from_defaults(),
    query_engine_tools=[sql_tool, rag_tool],
)
```

### 4.7 Multilingual Support

- Supports English, Hindi, and Marathi at minimum
- LLM instructed to detect query language and respond in the same language
- Especially important for parent role — regional language preferred
- No separate translation layer required — handled natively by the LLM

**System prompt instruction:**
```
Detect the language of the user's query and always respond in that same language.
Supported languages: English, Hindi, Marathi.
```

### 4.8 Proactive Notifications and Warnings

- **Attendance shortage:** Flagged when student drops below 75% in any subject — shown as dashboard chip
- **Library due-date reminder:** Surfaced if a book is due within 7 days
- **Fee deadline alert:** Shown if an unpaid fee has a due date within 14 days
- **Placement eligibility alert:** Notifies student when a new drive matches their profile

---

## 5. Data Domains

The system manages six primary data domains split between structured and unstructured storage.

### 5.1 Structured Data Domains (PostgreSQL)

| Domain | Key entities |
|--------|-------------|
| Academic | Courses, enrollments, grades (internal, external, total, grade), exam schedule |
| Attendance | Per-subject count, percentage, shortage status, medical leaves |
| Library | Books (ISBN, title, availability), transactions (issued, due date, fines, status) |
| Finance | Fee records (type, amount, due date, paid status), scholarships |
| Placements | Drives (company, role, CTC, eligibility), applications (status, rounds) |

### 5.2 Unstructured Data Domains (pgvector via RAG)

| Document type | Chunking strategy | Key metadata |
|---------------|-------------------|-------------|
| Notices and circulars | By paragraph, 200–400 words | audience, department, date |
| Syllabus PDFs | By unit/module | course_code, semester, department |
| Placement JDs | One chunk per company | company, eligible_departments, year |
| Holiday/event calendar | By month or quarter | audience=all, academic_year |

---

## 6. Database Schema

All primary keys are UUIDs. Foreign key relationships enforce data integrity across domains.

### 6.1 Core Identity Tables

```sql
-- Students
CREATE TABLE students (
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
CREATE TABLE faculty (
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
CREATE TABLE parents (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name VARCHAR NOT NULL,
  email VARCHAR UNIQUE NOT NULL,
  phone VARCHAR,
  linked_student_id UUID REFERENCES students(id),
  relation VARCHAR  -- 'father', 'mother', 'guardian'
);
```

### 6.2 Academic Tables

```sql
-- Courses
CREATE TABLE courses (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  course_code VARCHAR UNIQUE NOT NULL,
  course_name VARCHAR NOT NULL,
  department VARCHAR NOT NULL,
  semester INT NOT NULL,
  credits INT NOT NULL,
  faculty_id UUID REFERENCES faculty(id)
);

-- Enrollments (pivot between student and course)
CREATE TABLE enrollments (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  student_id UUID REFERENCES students(id),
  course_id UUID REFERENCES courses(id),
  academic_year VARCHAR NOT NULL,
  status VARCHAR DEFAULT 'active'
);

-- Grades
CREATE TABLE grades (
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
CREATE TABLE attendance (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  enrollment_id UUID REFERENCES enrollments(id),
  total_classes INT DEFAULT 0,
  attended INT DEFAULT 0,
  percentage FLOAT GENERATED ALWAYS AS (attended::float / NULLIF(total_classes, 0) * 100) STORED,
  status VARCHAR  -- 'regular', 'shortage', 'detained'
);
```

### 6.3 Library Tables

```sql
-- Books
CREATE TABLE books (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  isbn VARCHAR UNIQUE,
  title VARCHAR NOT NULL,
  author VARCHAR,
  category VARCHAR,
  total_copies INT DEFAULT 1,
  available_copies INT DEFAULT 1
);

-- Library Transactions
CREATE TABLE library_transactions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  student_id UUID REFERENCES students(id),
  book_id UUID REFERENCES books(id),
  issued_on DATE NOT NULL,
  due_date DATE NOT NULL,
  returned_on DATE,
  fine_amount FLOAT DEFAULT 0.0,
  status VARCHAR DEFAULT 'issued'  -- 'issued', 'returned', 'overdue'
);
```

### 6.4 Finance Tables

```sql
-- Fees
CREATE TABLE fees (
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
CREATE TABLE scholarships (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  student_id UUID REFERENCES students(id),
  name VARCHAR NOT NULL,
  amount FLOAT NOT NULL,
  status VARCHAR DEFAULT 'active',
  awarded_on DATE
);
```

### 6.5 Placement Tables

```sql
-- Placement Drives
CREATE TABLE placement_drives (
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
CREATE TABLE placement_applications (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  student_id UUID REFERENCES students(id),
  drive_id UUID REFERENCES placement_drives(id),
  applied_on DATE DEFAULT CURRENT_DATE,
  round_status VARCHAR,  -- 'applied', 'shortlisted', 'interview', 'rejected'
  final_status VARCHAR   -- 'selected', 'not_selected', 'in_progress'
);
```

### 6.6 Notices Table

```sql
-- Notices (feeds the RAG pipeline)
CREATE TABLE notices (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  title VARCHAR NOT NULL,
  category VARCHAR,  -- 'academic', 'finance', 'placement', 'general', 'holiday'
  content TEXT,
  file_url VARCHAR,  -- Supabase Storage path
  posted_by UUID REFERENCES faculty(id),
  posted_on DATE DEFAULT CURRENT_DATE,
  target_audience VARCHAR DEFAULT 'all'  -- 'all', 'CS', 'final_year', 'students', etc.
);
```

---

## 7. Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Frontend | Next.js + TailwindCSS + shadcn/ui | Chat UI, dashboards, role-aware screens |
| Authentication | Supabase Auth + JWT with role claims | Login, session management, role scoping |
| Backend | Python + FastAPI | API routes, middleware, orchestration |
| AI Framework | LlamaIndex | RAG pipeline, SQL chain, query router |
| ORM / DB bridge | SQLAlchemy | Connects LlamaIndex and FastAPI to PostgreSQL |
| LLM (generation) | Groq (Llama 3) or Google Gemini | Natural language response synthesis |
| LLM (embeddings) | Google text-embedding-004 | Vectorise document chunks for pgvector |
| Structured DB | Supabase PostgreSQL | All 14 relational tables |
| Vector DB | pgvector (within Supabase) | Embedded document chunks for RAG |
| File storage | Supabase Storage | Raw PDF files for notices, syllabi, JDs |
| PDF parsing | PyMuPDF + LlamaIndex loaders | Extract and chunk text from uploaded PDFs |
| Frontend deploy | Vercel | Next.js hosting with CI/CD from GitHub |
| Backend deploy | Render / Railway | FastAPI hosting with free tier support |

### 7.1 Key Python Dependencies

```txt
fastapi
uvicorn
python-jose[cryptography]     # JWT validation
sqlalchemy
psycopg2-binary               # PostgreSQL driver
llama-index-core
llama-index-vector-stores-postgres
llama-index-embeddings-google
llama-index-llms-groq
pymupdf                       # PDF parsing
python-multipart              # File upload support
supabase                      # Supabase Python client
```

### 7.2 Key Frontend Dependencies

```json
{
  "next": "latest",
  "tailwindcss": "latest",
  "@shadcn/ui": "latest",
  "@supabase/supabase-js": "latest",
  "@supabase/auth-helpers-nextjs": "latest"
}
```

---

## 8. System Architecture

### 8.1 Layer Overview

```
┌─────────────────────────────────────────────────────────────┐
│                FRONTEND — Next.js + Tailwind                 │
│     Login  |  Dashboard  |  Chat UI  |  File Upload          │
└──────────────────────────┬──────────────────────────────────┘
                           │ HTTPS + JWT
┌──────────────────────────▼──────────────────────────────────┐
│               AUTH — Supabase Auth                           │
│     JWT issued on login with role claims                      │
│     FastAPI middleware validates every request                │
└──────────────────────────┬──────────────────────────────────┘
                           │ Verified request + user context
┌──────────────────────────▼──────────────────────────────────┐
│               BACKEND — Python + FastAPI                     │
│     POST /chat  |  Context Builder  |  Response Formatter    │
└──────────────────────────┬──────────────────────────────────┘
                           │ Query + user context
┌──────────────────────────▼──────────────────────────────────┐
│               AI PIPELINE — LlamaIndex                       │
│                                                               │
│            ┌── RouterQueryEngine ──┐                         │
│            │                       │                         │
│   NLSQLTableQueryEngine    VectorStoreIndex                  │
│   (Text-to-SQL)            (RAG + metadata filter)           │
│            │                       │                         │
│            └──── LLM Synthesis ────┘                         │
│              Groq / Gemini                                    │
└──────────────┬────────────────────┬────────────────────────┘
               │                    │
┌──────────────▼──────┐  ┌──────────▼──────────────────────┐
│  Supabase PostgreSQL │  │  pgvector + Supabase Storage     │
│  14 relational tables│  │  Embedded chunks + raw PDFs      │
│  via SQLAlchemy      │  │  Google text-embedding-004        │
└─────────────────────┘  └──────────────────────────────────┘
```

### 8.2 Query Flow — End to End

```
1. User types query in chat (e.g., "Do I have any library fines?")
2. Next.js → POST /chat with { query, JWT } to FastAPI
3. FastAPI middleware decodes JWT → extracts { role, dept, year, student_id }
4. Context builder packages query + user context → passes to LlamaIndex
5. RouterQueryEngine classifies query → selects SQL engine or RAG engine (or both)
6a. NLSQLTableQueryEngine → generates SQL → queries PostgreSQL via SQLAlchemy
6b. VectorStoreIndex → embeds query → filters metadata → retrieves chunks from pgvector
7. Groq / Gemini receives results as context → generates natural language answer
8. FastAPI formats response → returns to Next.js
9. Frontend renders answer as text, table, or info card
```

### 8.3 Document Ingestion Flow

```
1. Faculty/Admin uploads PDF via dashboard
2. File saved to Supabase Storage → URL stored in notices table
3. Backend triggered:
   a. PyMuPDF extracts clean text from PDF
   b. LlamaIndex SentenceSplitter chunks text (300–500 words, 50-word overlap)
   c. Metadata attached per chunk: { doc_type, audience, department, year, posted_on }
   d. Google text-embedding-004 generates vector per chunk
   e. Chunks + vectors stored in pgvector
4. Document immediately queryable — available to students within seconds
```

### 8.4 FastAPI Route Structure

```
POST   /auth/login              → Supabase Auth, returns JWT
POST   /chat                    → Main query endpoint (LlamaIndex router)
POST   /documents/upload        → PDF upload + ingestion trigger
GET    /dashboard/stats         → Pre-fetched stat cards for dashboard
GET    /notices                 → List of notices for current user's role
GET    /health                  → Health check
```

### 8.5 Middleware Flow

```python
# Every request goes through this before reaching any route
@app.middleware("http")
async def auth_middleware(request: Request, call_next):
    token = request.headers.get("Authorization").split("Bearer ")[1]
    payload = decode_jwt(token)  # Validates signature + expiry
    request.state.user = {
        "role": payload["role"],
        "department": payload["department"],
        "year": payload["year"],
        "student_id": payload.get("student_id"),
        "linked_student_id": payload.get("linked_student_id")
    }
    return await call_next(request)
```

---

## 9. User Flows

### 9.1 Student Flow

1. Opens app → Login with college email and password
2. Supabase Auth issues JWT: `{ role: "student", department: "CS", year: 3, student_id: "uuid" }`
3. Redirected to **student dashboard** — CGPA, attendance %, pending fees, library dues pre-loaded
4. Suggested query chips shown based on data state (e.g., "Attendance low in DBMS — check now")
5. Student types or selects a query in natural language (any supported language)
6. AI responds within 3 seconds with a structured, personalised answer
7. Student can continue conversation or start a new query

### 9.2 Faculty Flow

1. Logs in → JWT: `{ role: "faculty", department: "CS" }`
2. **Faculty dashboard** shows department overview: class strength, average marks, defaulter count
3. Faculty queries class-level or department-level data in natural language
4. Faculty can upload a PDF notice → triggers background ingestion pipeline
5. Uploaded document immediately available for student queries

### 9.3 Admin Flow

1. Logs in → JWT: `{ role: "admin" }` (no department restriction)
2. **Admin dashboard** shows institution-wide metrics across all departments
3. Admin can query any data across all domains and roles without restriction
4. Admin can manage user accounts and upload bulk documents
5. Complex aggregate queries handled via SQL chain with no scoping applied

### 9.4 Parent Flow

1. Logs in → JWT: `{ role: "parent", linked_student_id: "uuid" }`
2. **Parent dashboard** shows child's key stats: attendance, CGPA, pending fees
3. Guided query buttons: "Check attendance", "View fees", "Exam schedule", "Library status"
4. Optional free-form text query also available
5. All queries automatically scoped to `linked_student_id` — no override possible
6. LLM responds in the same language as the query (Hindi / Marathi / English)

---

## 10. Non-Functional Requirements

### 10.1 Performance

| Operation | Target |
|-----------|--------|
| Structured query (SQL path) | < 3 seconds end-to-end |
| Document query (RAG path) | < 5 seconds end-to-end |
| Dashboard stat cards | < 1 second (pre-fetched on login) |
| Document ingestion after upload | < 30 seconds |

### 10.2 Security

- All API endpoints protected by JWT validation middleware — no unprotected routes
- Role-based data scoping enforced at retrieval layer — **not dependent on LLM compliance**
- Metadata filters applied before vector similarity search — no post-hoc filtering
- No raw SQL exposed to end users — all queries generated and validated internally
- Supabase Row Level Security (RLS) as an additional database-level safeguard
- HTTPS enforced on all client-server communication

### 10.3 Scalability

- Stateless FastAPI backend — horizontally scalable
- pgvector supports millions of vectors — document corpus can grow without architecture change
- Supabase handles connection pooling and query optimisation

### 10.4 Reliability

- Graceful fallback: if RAG retrieval returns no results, agent clearly states it couldn't find information
- If LLM call fails, backend returns a user-friendly error message — no raw error exposed
- JWT expiry handled gracefully — user redirected to login with session-expired message
- Document ingestion failures logged silently — do not affect existing chat functionality

---

## 11. Out of Scope (Hackathon Version)

The following features are acknowledged but explicitly excluded to maintain focus:

- Real-time push notifications / alerts (post-hackathon)
- Integration with live institutional SIS — mock/dummy data used for demo
- Mobile native app — web-responsive only
- Fine payment gateway — fee status shown, payment not processed
- Voice input / speech-to-text
- Admin analytics dashboard with charts
- Automated attendance marking via biometrics or QR
- Email/SMS notifications to students or parents

---

## 12. Future Roadmap

| Phase | Features |
|-------|---------|
| v1.1 — Post hackathon | Live SIS integration, push notifications, voice input |
| v1.2 — Pilot | Mobile app (React Native), payment gateway for fees |
| v2.0 — Scale | Multi-institution support, analytics dashboard, API for third-party SIS |
| v2.1 — Intelligence | Predictive alerts (dropout risk, placement probability), LLM fine-tuning on institutional data |

---

## Appendix: Mock Data Guide for Demo

To make the demo compelling, set up the following personas in your seed data:

### Demo Student Accounts

| Student | Scenario | Interesting queries |
|---------|----------|---------------------|
| Arjun Sharma (CS, Sem 5) | Low attendance in DBMS (68%), library book overdue | Attendance warning, library fine |
| Priya Patel (IT, Sem 6) | Eligible for TCS drive, all fees paid | Placement eligibility, clean record |
| Ravi More (CS, Sem 5) | Fee pending ₹12,000, good CGPA (8.4) | Fee reminder, placement eligibility |

### Demo Documents for Vector Store

| Document | Type | Audience |
|----------|------|----------|
| TCS Campus Drive Notice | placement_jd | CS, IT — Year 3 & 4 |
| Semester Exam Schedule | notice | All students |
| DBMS Syllabus (Sem 5) | syllabus | CS, Sem 5 |
| Fee Payment Deadline Circular | notice | All students |
| Gudi Padwa Holiday Notice | notice | All |

---

*End of Document — PRD v1.0 — AI-HACK-20*
