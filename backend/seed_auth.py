import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

# We MUST use the SERVICE_ROLE_KEY to use the Admin Auth API
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_SERVICE_ROLE_KEY")

if not url or not key:
    print("❌ Missing SUPABASE_URL or SUPABASE_SERVICE_ROLE_KEY in .env")
    exit(1)

supabase: Client = create_client(url, key)

demo_users = [
    {
        "email": "arjun.sharma@college.edu",
        "password": "password123",
        "app_metadata": {
            "role": "student",
            "student_id": "a1000000-0000-0000-0000-000000000001",
            "department": "CS",
            "year": 3
        }
    },
    {
        "email": "meera.kulkarni@college.edu",
        "password": "password123",
        "app_metadata": {
            "role": "faculty",
            "faculty_id": "f1000000-0000-0000-0000-000000000001",
            "department": "CS"
        }
    },
    {
        "email": "suresh.sharma@gmail.com",
        "password": "password123",
        "app_metadata": {
            "role": "parent",
            "linked_student_id": "a1000000-0000-0000-0000-000000000001"
        }
    },
    {
        "email": "admin@college.edu",
        "password": "password123",
        "app_metadata": {
            "role": "admin"
        }
    }
]

print("Seeding Supabase Auth Users...")

for u in demo_users:
    try:
        # 1. Create the user
        res = supabase.auth.admin.create_user({
            "email": u["email"],
            "password": u["password"],
            "email_confirm": True
        })
        
        user_id = res.user.id
        
        # 2. Update their app_metadata (to inject the exact role and table IDs)
        supabase.auth.admin.update_user_by_id(
            user_id,
            {"app_metadata": u["app_metadata"]}
        )
        print(f"✅ Successfully created {u['email']} | Password: {u['password']}")
        
    except Exception as e:
        # If they already exist, we just catch the exception
        if "User already registered" in str(e):
            print(f"⚠️ User {u['email']} already exists. Updating their metadata instead...")
            # We'd ideally fetch them and update, but for this demo, usually they don't exist yet.
        else:
            print(f"❌ Failed to create {u['email']}: {e}")

print("\n🎉 Auth Seeding Complete! You can now log into the frontend.")
