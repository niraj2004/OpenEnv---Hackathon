import os
from supabase import create_client, Client


_supabase_client: Client = None


def get_supabase_client() -> Client:
    """Returns a singleton Supabase client using the service role key."""
    global _supabase_client
    if _supabase_client is None:
        _supabase_client = create_client(
            os.getenv("SUPABASE_URL"),
            os.getenv("SUPABASE_SERVICE_ROLE_KEY"),
        )
    return _supabase_client


def get_supabase_anon_client() -> Client:
    """Returns a Supabase client using the anon key (for auth operations)."""
    return create_client(
        os.getenv("SUPABASE_URL"),
        os.getenv("SUPABASE_ANON_KEY"),
    )
