# 🎓 AI Academic Agent (GCOERC)

An intelligent, context-aware chatbot designed to unify access to institutional data. The agent securely resolves natural language questions into accurate SQL queries across the university's database. It handles complex analytics, dynamically filters based on user roles (Student, Faculty, Parent, Admin), and maintains complete conversation memory for follow-up context.

![Dashboard Preview](https://via.placeholder.com/800x400.png?text=AI+Academic+Agent+Dashboard) <!-- Replace with your actual screenshot -->

## ✨ Key Features
- **Role-Based Access Control (RBAC):** Strict database-level scoping so students only see their grades, faculty only see their departments, and admins see global aggregates.
- **Multilingual Support:** Queries can be asked and answered in English, Hindi, and Marathi automatically.
- **Text-to-SQL Engine:** Leverages LlamaIndex to dynamically generate performant Postgres SQL queries from natural language (e.g. "What is the average CGPA for CS?").
- **Conversation Memory:** Uses an LLM pass to resolve pronouns (e.g. "What was my attendance?" -> "What was Arjun's attendance?") before hitting the SQL database.
- **RAG for Notices:** Analyzes un-structured institutional guidelines and notices alongside structured relational data.
- **Minimalist ChatGPT-like UI:** A clean frontend with sidebars displaying relevant analytics built with Shadcn UI and Tailwind CSS.

---

## 🏗️ Tech Stack

**Frontend:**
- [Next.js](https://nextjs.org/) (React framework)
- [Tailwind CSS](https://tailwindcss.com/)
- [Shadcn UI](https://ui.shadcn.com/)
- Lucide Icons

**Backend:**
- [FastAPI](https://fastapi.tiangolo.com/) (Python)
- [LlamaIndex](https://www.llamaindex.ai/) (Data Framework for LLMs)
- [Groq](https://groq.com/) (Ultra-fast LLM Inference API)
- [Supabase](https://supabase.com/) (PostgreSQL & Vector Store for RAG)
- SQLAlchemy & asyncpg

---

## 🚀 Getting Started

### 1. Prerequisites
- Node.js (v18+)
- Python (v3.10+)
- A [Supabase](https://supabase.com/) account
- A [Groq](https://console.groq.com/) API Key

### 2. Database Setup (Supabase)
1. In your Supabase project, go to the SQL Editor.
2. Run `backend/migrations/001_initial_schema.sql` to generate tables and trigger PGVector.
3. Run `backend/migrations/002_seed_data.sql` to inject foundational data (courses, initial users, etc).

### 3. Backend Setup
Navigate to the `backend` folder and set up the Python environment:

```bash
cd backend
python -m venv venv

# Activate on Windows:
.\venv\Scripts\activate
# Activate on Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

**Environment Variables (`backend/.env`):**
Create a `.env` file in the backend folder:
```text
SUPABASE_URL=your_supabase_project_url
SUPABASE_SERVICE_ROLE_KEY=your_service_role_key
SUPABASE_DB_URL=postgresql://postgres:[PASSWORD]@[HOST]:[PORT]/postgres
GROQ_API_KEY=your_groq_api_key
```

**Seed Mock Data & Auth:**
```bash
# Register demo users in Supabase Auth
python seed_auth.py

# Generate 75 simulated students with enrollments, grades, attendance, and placements
python seed_mock_data.py
```

**Run the Server:**
```bash
uvicorn main:app --reload
```
*API will run on `http://127.0.0.1:8000`*

---

### 4. Frontend Setup
Navigate to the `frontend` directory:

```bash
cd frontend

# Install dependencies
npm install
```

**Environment Variables (`frontend/.env.local`):**
Create a `.env.local` file in the frontend folder:
```text
NEXT_PUBLIC_SUPABASE_URL=your_supabase_project_url
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_supabase_anon_key
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

**Run the Client:**
```bash
npm run dev
```
*App will run on `http://localhost:3000`*

---

## 🧪 Demo Login Credentials
After running `seed_auth.py`, you can test different personas using these generated credentials:

| Role | Email | Password | Allowed Scope |
|---|---|---|---|
| **Admin** | `admin@college.edu` | `password123` | Global analytics (all departments) |
| **Faculty** | `meera.kulkarni@college.edu`| `password123` | CS Department Students only |
| **Student** | `arjun.sharma@college.edu` | `password123` | Arjun's specific profile & metrics |
| **Parent** | `suresh.sharma@gmail.com` | `password123` | Arjun's metrics & fees only |

## 🛡️ Data Guardrails
The backend enforces strict data guardrails using a multi-agent prompt flow. If a user asks a query outside of academics (e.g. sports or politics), or a faculty member asks for restricted student financials, the LLM intercepts the query before constructing SQL and blocks the sequence gracefully.

---
*Built for the OpenEnv Hackathon*
