from database.supabase_client import supabase


def get_courses_by_career(career_title):
    """
    Fetches courses related to a specific career title.
    Join logic: career -> career_skills -> skills -> courses
    Supabase (PostgREST) allows nested querying.
    """
    try:
        # 1. Get career ID
        career_response = supabase.table('careers').select(
            'id').eq('title', career_title).execute()
        if not career_response.data:
            return []

        career_id = career_response.data[0]['id']

        # 2. Get skill IDs for this career
        # joining career_skills
        cs_response = supabase.table('career_skills').select(
            'skill_id').eq('career_id', career_id).execute()
        skill_ids = [item['skill_id'] for item in cs_response.data]

        if not skill_ids:
            return []

        # 3. Get courses for these skills
        # PostgREST 'in' filter
        courses_response = supabase.table('courses').select(
            'title, provider, link').in_('skill_id', skill_ids).execute()
        return courses_response.data

    except Exception as e:
        print(f"Error fetching courses: {e}")
        return []


def get_all_careers():
    """Fetches all careers."""
    try:
        response = supabase.table('careers').select('*').execute()
        return response.data
    except Exception as e:
        print(f"Error fetching careers: {e}")
        return []


def get_admin_stats():
    """Fetches stats for admin dashboard."""
    stats = {'students': 0, 'careers': 0}
    try:
        # Count students (users with role student)
        # Note: We can't easily count auth.users from client without admin rights or specific RLS.
        # However, we can track them in a 'public.users' or check 'student_profiles' if we synced them.
        # For now, let's assume we can querying student_profiles table or just count careers for demo.
        # Since we don't have a public users table synchronized yet in the schema I provided (I only did student_profiles),
        # let's try to count student_profiles.

        # Checking student_profiles
        students_res = supabase.table('student_profiles').select(
            'user_id', count='exact').execute()
        stats['students'] = students_res.count if students_res.count is not None else len(
            students_res.data)

        # Count careers
        careers_res = supabase.table('careers').select(
            'id', count='exact').execute()
        stats['careers'] = careers_res.count if careers_res.count is not None else len(
            careers_res.data)

    except Exception as e:
        print(f"Error fetching stats: {e}")

    return stats


def init_db():
    print("Database initialized via Supabase.")
