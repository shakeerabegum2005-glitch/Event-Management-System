# from flask import Blueprint, render_template, session, redirect, url_for

# admin_bp = Blueprint("admin", __name__, template_folder="../../templates/admin")

# @admin_bp.route("/dashboard")
# def admin_dashboard():
#      if session.get("role") == "admin":
#         return render_template("admin/dashboard.html", user=session.get("username"))

#      return redirect(url_for("auth.login"))
# # from flask import session, redirect, url_for

# @admin_bp.route("/logout")
# def logout():
#     session.clear()  # Clear all session data
#     return redirect(url_for("auth.login"))  # Redirect to login page
from flask import Blueprint, render_template, session, redirect, url_for,request
from flask import jsonify
from db import get_db_connection
import random
import datetime
from datetime import date, datetime



admin_bp = Blueprint("admin", __name__, template_folder="../templates/admin")

# ---------------- Dashboard ----------------
@admin_bp.route("/dashboard", endpoint="admin_dashboard")
def admin_dashboard():
    if session.get("role") == "admin":
        return render_template("admin/dashboard.html", user=session.get("username"))
    return redirect(url_for("auth.login"))

# ---------------- Manage Users ----------------
@admin_bp.route("/manage_user", endpoint="manage_user")
def manage_user():
    if session.get("role") == "admin":
        return render_template("admin/manage_user.html", user=session.get("username"))
    return redirect(url_for("auth.login"))

# ---------------- Event Proposals ----------------
@admin_bp.route("/event-proposals", endpoint="event_proposals")
def event_proposals():
    if session.get("role") == "admin":
        return render_template("admin/event_proposals.html", user=session.get("username"))
    return redirect(url_for("auth.login"))

# ---------------- Monitor Events ----------------
@admin_bp.route("/monitor-events", endpoint="monitor_events")
def monitor_events():
    if session.get("role") == "admin":
        return render_template("admin/monitor_events.html", user=session.get("username"))
    return redirect(url_for("auth.login"))

# ---------------- Reports ----------------
@admin_bp.route("/reports", endpoint="reports")
def reports():
    if session.get("role") == "admin":
        return render_template("admin/reports.html", user=session.get("username"))
    return redirect(url_for("auth.login"))

# ---------------- Settings ----------------
@admin_bp.route("/settings", endpoint="settings")
def settings():
    if session.get("role") == "admin":
        return render_template("admin/settings.html", user=session.get("username"))
    return redirect(url_for("auth.login"))

# ---------------- Logout ----------------
@admin_bp.route("/logout", endpoint="logout")
def logout():
    session.clear()  # Clear all session data
    return redirect(url_for("auth.login"))  # Redirect to login page

# @admin_bp.route("/stats")
# def admin_stats():
#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)

#     # Total Events
#     cursor.execute("SELECT COUNT(*) AS total_events FROM events")
#     total_events = cursor.fetchone()["total_events"]

#     # Participants (status column ledu -> just total count)
#     cursor.execute("SELECT COUNT(*) AS total_participants FROM participants")
#     active_participants = cursor.fetchone()["total_participants"]

#     # Volunteers
#     cursor.execute("SELECT COUNT(*) AS total_volunteers FROM volunteers")
#     volunteers_count = cursor.fetchone()["total_volunteers"]

#     # Organizers
#     cursor.execute("SELECT COUNT(*) AS total_organizers FROM organizers")
#     organizers_count = cursor.fetchone()["total_organizers"]

#     # Monthly Events
#     cursor.execute("""
#         SELECT MONTH(event_date) AS month, COUNT(*) AS count
#         FROM events
#         GROUP BY MONTH(event_date)
#     """)
#     monthly_counts = {row["month"]: row["count"] for row in cursor.fetchall()}

#     cursor.close()
#     conn.close()

#     return jsonify({
#         "total_events": total_events,
#         "active_participants": active_participants,
#         "volunteers_count": _count,
#         "organizers_count": organizers_count,
#         "jan_events": monthly_counts.get(1, 0),
#         "feb_events": monthly_counts.get(2, 0),
#         "mar_events": monthly_counts.get(3, 0),
#         "apr_events": monthly_counts.get(4, 0),
#         "may_events": monthly_counts.get(5, 0),
#         "jun_events": monthly_counts.get(6, 0),
#     })
# ... (keep all your existing imports and other admin page routes)

# ===================================================================
# DASHBOARD STATS API (New and Improved)
# ===================================================================
# @admin_bp.route("/stats", endpoint="stats")
# def admin_stats():
#     """Gathers all statistics for the main admin dashboard."""
#     conn = get_db_connection()
#     if not conn:
#         return jsonify({"error": "Database connection failed"}), 500
        
#     cursor = conn.cursor(dictionary=True)
#     dashboard_data = {}

#     try:
#         # 1. Top Stat Cards
#         cursor.execute("SELECT COUNT(*) AS count FROM events")
#         dashboard_data['total_events'] = cursor.fetchone()['count']
        
#         cursor.execute("SELECT COUNT(*) AS count FROM participants")
#         dashboard_data['active_participants'] = cursor.fetchone()['count']

#         # Count users with the role_id for 'volunteer' (assuming ID is 3)
#         cursor.execute("SELECT COUNT(*) AS count FROM users WHERE role_id = 3")
#         dashboard_data['volunteers_count'] = cursor.fetchone()['count']

#         # Count users with the role_id for 'organizer' (assuming ID is 2)
#         cursor.execute("SELECT COUNT(*) AS count FROM users WHERE role_id = 2")
#         dashboard_data['organizers_count'] = cursor.fetchone()['count']

#         # 2. Bar Chart: Events created per month (last 6 months)
#         cursor.execute("""
#             SELECT MONTH(created_at) AS month, COUNT(event_id) AS count
#             FROM events
#             WHERE created_at >= DATE_SUB(NOW(), INTERVAL 6 MONTH)
#             GROUP BY MONTH(created_at)
#         """)
#         dashboard_data['monthly_events'] = {row['month']: row['count'] for row in cursor.fetchall()}

#         # 3. Line Chart: Volunteer sign-ups per month (dummy data for now)
#         # In a real app, you would have a 'volunteers' table with a signup_date
#         # For now, we'll generate some plausible random data
#         dashboard_data['monthly_volunteers'] = {
#             1: random.randint(5, 15), 2: random.randint(10, 20), 3: random.randint(15, 25),
#             4: random.randint(20, 30), 5: random.randint(25, 35), 6: random.randint(30, 40)
#         }
        
#         # 4. Pie Chart: Registration types (dummy data for now)
#         # In a real app, 'participants' table might have a 'registration_type' column
#         dashboard_data['registration_types'] = [
#             {'type': 'Online', 'count': random.randint(100, 200)},
#             {'type': 'Walk-ins', 'count': random.randint(20, 50)},
#             {'type': 'Group', 'count': random.randint(40, 80)}
#         ]

#         # 5. Doughnut Chart: Event categories
#         cursor.execute("""
#             SELECT category, COUNT(event_id) AS count 
#             FROM events 
#             WHERE category IS NOT NULL AND category != ''
#             GROUP BY category
#         """)
#         dashboard_data['event_categories'] = cursor.fetchall()
        
#         # 6. Table: Recent Event Proposals
#         cursor.execute("""
#             SELECT 
#                 p.proposal_id, p.event_name, p.status,
#                 p.event_date, CONCAT(u.first_name, ' ', u.last_name) AS organizer_name
#             FROM event_proposals p
#             JOIN users u ON p.proposed_by_user_id = u.id
#             WHERE p.status = 'pending'
#             ORDER BY p.proposed_date DESC
#             LIMIT 5;
#         """)
#         proposals = cursor.fetchall()
#         # Format dates
#         for p in proposals:
#             if p.get('event_date'):
#                 p['event_date'] = p['event_date'].strftime('%b %d, %Y')
#         dashboard_data['recent_proposals'] = proposals

#     except Exception as e:
#         print(f"❌ DATABASE ERROR in admin_stats: {e}")
#         return jsonify({"error": "Failed to fetch dashboard stats"}), 500
#     finally:
#         cursor.close()
#         conn.close()

#     return jsonify(dashboard_data)
# @admin_bp.route("/stats", endpoint="stats")
# def admin_stats():
#     """Gathers all statistics for the main admin dashboard."""
#     conn = get_db_connection()
#     if not conn:
#         return jsonify({"error": "Database connection failed"}), 500
        
#     cursor = conn.cursor(dictionary=True)
#     dashboard_data = {}

#     try:
#         # 1. Top Stat Cards
#         cursor.execute("SELECT COUNT(*) AS count FROM events")
#         dashboard_data['total_events'] = cursor.fetchone()['count']
        
#         cursor.execute("SELECT COUNT(*) AS count FROM participants")
#         dashboard_data['active_participants'] = cursor.fetchone()['count']

#         # --- FIX APPLIED HERE ---
#         # Count users with the role 'volunteer'
#         cursor.execute("SELECT COUNT(*) AS count FROM users WHERE role = 'volunteer'")
#         dashboard_data['volunteers_count'] = cursor.fetchone()['count']

#         # Count users with the role 'organizer'
#         cursor.execute("SELECT COUNT(*) AS count FROM users WHERE role = 'organizer'")
#         dashboard_data['organizers_count'] = cursor.fetchone()['count']
#         # --- END OF FIX ---

#         # 2. Bar Chart: Events created per month (last 6 months)
#         cursor.execute("""
#             SELECT MONTH(created_at) AS month, COUNT(event_id) AS count
#             FROM events
#             WHERE created_at >= DATE_SUB(NOW(), INTERVAL 6 MONTH)
#             GROUP BY MONTH(created_at)
#         """)
#         dashboard_data['monthly_events'] = {row['month']: row['count'] for row in cursor.fetchall()}

#         # 3. Line Chart: Volunteer sign-ups per month (dummy data for now)
#         dashboard_data['monthly_volunteers'] = {
#             1: random.randint(5, 15), 2: random.randint(10, 20), 3: random.randint(15, 25),
#             4: random.randint(20, 30), 5: random.randint(25, 35), 6: random.randint(30, 40)
#         }
        
#         # 4. Pie Chart: Registration types (dummy data for now)
#         dashboard_data['registration_types'] = [
#             {'type': 'Online', 'count': random.randint(100, 200)},
#             {'type': 'Walk-ins', 'count': random.randint(20, 50)},
#             {'type': 'Group', 'count': random.randint(40, 80)}
#         ]

#         # 5. Doughnut Chart: Event categories
#         cursor.execute("""
#             SELECT category, COUNT(event_id) AS count 
#             FROM events 
#             WHERE category IS NOT NULL AND category != ''
#             GROUP BY category
#         """)
#         dashboard_data['event_categories'] = cursor.fetchall()
        
#         # 6. Table: Recent Event Proposals
#         cursor.execute("""
#             SELECT 
#                 p.proposal_id, p.event_name, p.status,
#                 p.event_date, CONCAT(u.first_name, ' ', u.last_name) AS organizer_name
#             FROM event_proposals p
#             JOIN users u ON p.proposed_by_user_id = u.id
#             WHERE p.status = 'pending'
#             ORDER BY p.proposed_date DESC
#             LIMIT 5;
#         """)
#         proposals = cursor.fetchall()
#         # Format dates
#         for p in proposals:
#             if p.get('event_date'):
#                 p['event_date'] = p['event_date'].strftime('%b %d, %Y')
#         dashboard_data['recent_proposals'] = proposals

#     except Exception as e:
#         # This block was likely being triggered before the fix
#         print(f"❌ DATABASE ERROR in admin_stats: {e}")
#         return jsonify({"error": "Failed to fetch dashboard stats"}), 500
#     finally:
#         cursor.close()
#         conn.close()

#     return jsonify(dashboard_data)
# In your blueprint file (e.g., admin_bp.py)
import random # Keep this import if you still have other dummy data

# @admin_bp.route("/stats", endpoint="stats")
# def admin_stats():
#     """Gathers all statistics for the main admin dashboard."""
#     conn = get_db_connection()
#     if not conn:
#         return jsonify({"error": "Database connection failed"}), 500
        
#     cursor = conn.cursor(dictionary=True)
#     dashboard_data = {}

#     try:
#         # 1. Top Stat Cards (Corrected Queries)
#         cursor.execute("SELECT COUNT(*) AS count FROM events")
#         dashboard_data['total_events'] = cursor.fetchone()['count']
        
#         # This now correctly counts from the registrations table
#         cursor.execute("SELECT COUNT(DISTINCT participant_id) AS count FROM registrations")
#         dashboard_data['active_participants'] = cursor.fetchone()['count']

#         # This correctly counts users with the 'volunteer' role
#         cursor.execute("SELECT COUNT(*) AS count FROM users WHERE role = 'volunteer'")
#         dashboard_data['volunteers_count'] = cursor.fetchone()['count']

#         # This correctly counts users with the 'organizer' role
#         cursor.execute("SELECT COUNT(*) AS count FROM users WHERE role = 'organizer'")
#         dashboard_data['organizers_count'] = cursor.fetchone()['count']
        
#         # 2. Bar Chart: Events created per month
#         cursor.execute("""
#             SELECT MONTH(created_at) AS month, COUNT(event_id) AS count
#             FROM events
#             WHERE created_at >= DATE_SUB(NOW(), INTERVAL 6 MONTH)
#             GROUP BY MONTH(created_at)
#         """)
#         dashboard_data['monthly_events'] = {row['month']: row['count'] for row in cursor.fetchall()}

#         # --- FIX #3: REAL DATA FOR VOLUNTEER SIGNUPS CHART ---
#         # This replaces the random data with a real database query
#         cursor.execute("""
#             SELECT MONTH(created_at) AS month, COUNT(id) AS count
#             FROM users
#             WHERE role = 'volunteer' AND created_at >= DATE_SUB(NOW(), INTERVAL 6 MONTH)
#             GROUP BY MONTH(created_at)
#         """)
#         dashboard_data['monthly_volunteers'] = {row['month']: row['count'] for row in cursor.fetchall()}
#         # --- END OF FIX ---
        
#         # 4. Pie Chart: Registration types (still dummy data)
#         dashboard_data['registration_types'] = [
#             {'type': 'Online', 'count': random.randint(100, 200)},
#             {'type': 'Walk-ins', 'count': random.randint(20, 50)},
#             {'type': 'Group', 'count': random.randint(40, 80)}
#         ]

#         # 5. Doughnut Chart: Event categories
#         cursor.execute("""
#             SELECT category, COUNT(event_id) AS count 
#             FROM events 
#             WHERE category IS NOT NULL AND category != ''
#             GROUP BY category
#         """)
#         dashboard_data['event_categories'] = cursor.fetchall()
        
#         # 6. Table: Recent Event Proposals
#         cursor.execute("""
#     SELECT 
#         p.proposal_id, p.event_name, p.status,
#         p.event_date, CONCAT(u.first_name, ' ', u.last_name) AS organizer_name
#     FROM event_proposals p
#     JOIN users u ON p.proposed_by_user_id = u.id
    
#     -- THIS IS THE FILTER --
#     WHERE p.status = 'pending'  -- It only looks for the word 'pending'
#     -- END OF FILTER --

#     ORDER BY p.proposed_date DESC
#     LIMIT 5;
# """)
#         proposals = cursor.fetchall()
#         for p in proposals:
#             if p.get('event_date'):
#                 p['event_date'] = p['event_date'].strftime('%b %d, %Y')
#         dashboard_data['recent_proposals'] = proposals

#     except Exception as e:
#         print(f"❌ DATABASE ERROR in admin_stats: {e}")
#         return jsonify({"error": "Failed to fetch dashboard stats"}), 500
#     finally:
#         cursor.close()
#         conn.close()

    # return jsonify(dashboard_data)
# @admin_bp.route("/stats", endpoint="stats")
# def admin_stats():
#     """Gathers all statistics for the main admin dashboard."""
#     conn = get_db_connection()
#     if not conn:
#         return jsonify({"error": "Database connection failed"}), 500
        
#     cursor = conn.cursor(dictionary=True)
#     dashboard_data = {}

#     try:
#         # 1. Data for Stat Cards
#         cursor.execute("SELECT COUNT(*) AS count FROM events")
#         dashboard_data['total_events'] = cursor.fetchone()['count']
        
#         cursor.execute("SELECT COUNT(DISTINCT participant_id) AS count FROM registrations")
#         dashboard_data['active_participants'] = cursor.fetchone()['count']

#         cursor.execute("SELECT COUNT(*) AS count FROM users WHERE role = 'volunteer'")
#         dashboard_data['volunteers_count'] = cursor.fetchone()['count']

#         cursor.execute("SELECT COUNT(*) AS count FROM users WHERE role = 'organizer'")
#         dashboard_data['organizers_count'] = cursor.fetchone()['count']
        
#         # 2. Data for Events Bar Chart (last 6 months)
#         cursor.execute("""
#             SELECT MONTH(created_at) AS month, COUNT(event_id) AS count
#             FROM events
#             WHERE created_at >= DATE_SUB(NOW(), INTERVAL 6 MONTH)
#             GROUP BY MONTH(created_at)
#         """)
#         dashboard_data['monthly_events'] = {row['month']: row['count'] for row in cursor.fetchall()}

#         # 3. Data for Volunteer Line Chart (new signups in last 6 months)
#         cursor.execute("""
#             SELECT MONTH(created_at) AS month, COUNT(id) AS count
#             FROM users
#             WHERE role = 'volunteer' AND created_at >= DATE_SUB(NOW(), INTERVAL 6 MONTH)
#             GROUP BY MONTH(created_at)
#         """)
#         dashboard_data['monthly_volunteers'] = {row['month']: row['count'] for row in cursor.fetchall()}
        
#         # 4. Data for Registration Types Pie Chart (placeholder data)
#         # TODO: Replace with a real query from your 'registrations' table if you have a 'type' column.
#         dashboard_data['registration_types'] = [
#             {'type': 'Online', 'count': random.randint(100, 200)},
#             {'type': 'Walk-ins', 'count': random.randint(20, 50)},
#             {'type': 'Group', 'count': random.randint(40, 80)}
#         ]

#         # 5. Data for Event Categories Doughnut Chart
#         cursor.execute("""
#             SELECT category, COUNT(event_id) AS count 
#             FROM events 
#             WHERE category IS NOT NULL AND category != ''
#             GROUP BY category
#         """)
#         dashboard_data['event_categories'] = cursor.fetchall()
        
#         # 6. Data for Recent Proposals Table
#         cursor.execute("""
#             SELECT 
#                 p.proposal_id, p.event_name, p.status,
#                 p.event_date, CONCAT(u.first_name, ' ', u.last_name) AS organizer_name
#             FROM event_proposals p
#             JOIN users u ON p.proposed_by_user_id = u.id
#             WHERE p.status = 'pending'
#             ORDER BY p.proposed_date DESC
#             LIMIT 5
#         """)
#         proposals = cursor.fetchall()
#         for p in proposals:
#             if p.get('event_date'):
#                 p['event_date'] = p['event_date'].strftime('%b %d, %Y') # Format date nicely
#         dashboard_data['recent_proposals'] = proposals

#     except Exception as e:
#         print(f"❌ DATABASE ERROR in admin_stats: {e}")
#         return jsonify({"error": "Failed to fetch dashboard stats"}), 500
#     finally:
#         cursor.close()
#         conn.close()
    
#     return jsonify(dashboard_data)
# import random
# from flask import jsonify
# from db import get_db_connection # Assuming you have this helper

# ... your other blueprint setup ...

# @admin_bp.route("/stats", endpoint="stats")
# def admin_stats():
#     """Gathers all statistics for the main admin dashboard."""
#     conn = get_db_connection()
#     if not conn:
#         return jsonify({"error": "Database connection failed"}), 500
        
#     cursor = conn.cursor(dictionary=True)
#     dashboard_data = {}

#     try:
#         # 1. Data for Stat Cards
#         cursor.execute("SELECT COUNT(*) AS count FROM events")
#         dashboard_data['total_events'] = cursor.fetchone()['count']
        
#         cursor.execute("SELECT COUNT(DISTINCT participant_id) AS count FROM registrations")
#         dashboard_data['active_participants'] = cursor.fetchone()['count']

#         cursor.execute("SELECT COUNT(*) AS count FROM users WHERE role = 'volunteer'")
#         dashboard_data['volunteers_count'] = cursor.fetchone()['count']

#         cursor.execute("SELECT COUNT(*) AS count FROM users WHERE role = 'organizer'")
#         dashboard_data['organizers_count'] = cursor.fetchone()['count']
        
#         # --- DEBUGGING: Print the fetched stats ---
#         print("--- Fetched Admin Stats ---")
#         print(f"Total Events: {dashboard_data['total_events']}")
#         print(f"Active Participants: {dashboard_data['active_participants']}")
#         print(f"Volunteers Count: {dashboard_data['volunteers_count']}")
#         print(f"Organizers Count: {dashboard_data['organizers_count']}")
#         print("---------------------------")
#         # --- End Debugging ---

#         # 2. Data for Events Bar Chart (last 6 months)
#         cursor.execute("""
#             SELECT MONTH(created_at) AS month, COUNT(event_id) AS count
#             FROM events
#             WHERE created_at >= DATE_SUB(NOW(), INTERVAL 6 MONTH)
#             GROUP BY MONTH(created_at)
#         """)
#         dashboard_data['monthly_events'] = {row['month']: row['count'] for row in cursor.fetchall()}

#         # 3. Data for Volunteer Line Chart (new signups in last 6 months)
#         cursor.execute("""
#             SELECT MONTH(created_at) AS month, COUNT(id) AS count
#             FROM users
#             WHERE role = 'volunteer' AND created_at >= DATE_SUB(NOW(), INTERVAL 6 MONTH)
#             GROUP BY MONTH(created_at)
#         """)
#         dashboard_data['monthly_volunteers'] = {row['month']: row['count'] for row in cursor.fetchall()}
        
#         # 4. Data for Registration Types Pie Chart
#         # This is using random data, which is fine for now.
#         dashboard_data['registration_types'] = [
#             {'type': 'Online', 'count': 150},
#             {'type': 'Walk-ins', 'count': 30},
#             {'type': 'Group', 'count': 60}
#         ]

#         # 5. Data for Event Categories Doughnut Chart
#         cursor.execute("""
#             SELECT category, COUNT(event_id) AS count 
#             FROM events 
#             WHERE category IS NOT NULL AND category != ''
#             GROUP BY category
#         """)
#         dashboard_data['event_categories'] = cursor.fetchall()
        
#         # 6. Data for Recent Proposals Table
#         cursor.execute("""
#             SELECT 
#                 p.proposal_id, p.event_name, p.status,
#                 p.event_date, CONCAT(u.first_name, ' ', u.last_name) AS organizer_name
#             FROM event_proposals p
#             JOIN users u ON p.proposed_by_user_id = u.id
#             WHERE p.status = 'pending'
#             ORDER BY p.proposed_date DESC
#             LIMIT 5
#         """)
#         proposals = cursor.fetchall()
#         for p in proposals:
#             if p.get('event_date'):
#                 p['event_date'] = p['event_date'].strftime('%b %d, %Y')
#         dashboard_data['recent_proposals'] = proposals

#     except Exception as e:
#         print(f"❌ DATABASE ERROR in admin_stats: {e}")
#         return jsonify({"error": "Failed to fetch dashboard stats"}), 500
#     finally:
#         cursor.close()
#         conn.close()
    
#     return jsonify(dashboard_data)
# COPY AND PASTE THIS ENTIRE FUNCTION INTO YOUR PYTHON FILE

@admin_bp.route("/stats", endpoint="stats")
def admin_stats():
    """Gathers all statistics for the main admin dashboard."""
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
        
    cursor = conn.cursor(dictionary=True)
    dashboard_data = {}

    try:
        # 1. Data for Stat Cards
        cursor.execute("SELECT COUNT(*) AS count FROM events")
        dashboard_data['total_events'] = cursor.fetchone()['count']
        
        # --- THIS IS THE CORRECTED LINE ---
        cursor.execute("SELECT COUNT(*) AS count FROM users WHERE role = 'participant'")
        dashboard_data['active_participants'] = cursor.fetchone()['count']

        cursor.execute("SELECT COUNT(*) AS count FROM users WHERE role = 'volunteer'")
        dashboard_data['volunteers_count'] = cursor.fetchone()['count']

        cursor.execute("SELECT COUNT(*) AS count FROM users WHERE role = 'organizer'")
        dashboard_data['organizers_count'] = cursor.fetchone()['count']
        
        # --- DEBUGGING PRINT STATEMENTS ARE INCLUDED HERE ---
        print("--- Fetched Admin Stats ---")
        print(f"Total Events: {dashboard_data['total_events']}")
        print(f"--> Active Participants: {dashboard_data['active_participants']} <-- THIS IS THE NUMBER TO CHECK")
        print(f"Volunteers Count: {dashboard_data['volunteers_count']}")
        print(f"Organizers Count: {dashboard_data['organizers_count']}")
        print("---------------------------")
        # --- End Debugging ---

        # 2. Data for Events Bar Chart (last 6 months)
        cursor.execute("""
            SELECT MONTH(created_at) AS month, COUNT(event_id) AS count
            FROM events
            WHERE created_at >= DATE_SUB(NOW(), INTERVAL 6 MONTH)
            GROUP BY MONTH(created_at)
        """)
        dashboard_data['monthly_events'] = {row['month']: row['count'] for row in cursor.fetchall()}

        # 3. Data for Volunteer Line Chart (new signups in last 6 months)
        cursor.execute("""
            SELECT MONTH(created_at) AS month, COUNT(id) AS count
            FROM users
            WHERE role = 'volunteer' AND created_at >= DATE_SUB(NOW(), INTERVAL 6 MONTH)
            GROUP BY MONTH(created_at)
        """)
        dashboard_data['monthly_volunteers'] = {row['month']: row['count'] for row in cursor.fetchall()}
        
        # 4. Data for Registration Types Pie Chart
        dashboard_data['registration_types'] = [
            {'type': 'Online', 'count': 150},
            {'type': 'Walk-ins', 'count': 30},
            {'type': 'Group', 'count': 60}
        ]

        # 5. Data for Event Categories Doughnut Chart
        cursor.execute("""
            SELECT category, COUNT(event_id) AS count 
            FROM events 
            WHERE category IS NOT NULL AND category != ''
            GROUP BY category
        """)
        dashboard_data['event_categories'] = cursor.fetchall()
        
        # 6. Data for Recent Proposals Table
        cursor.execute("""
            SELECT 
                p.proposal_id, p.event_name, p.status,
                p.event_date, CONCAT(u.first_name, ' ', u.last_name) AS organizer_name
            FROM event_proposals p
            JOIN users u ON p.proposed_by_user_id = u.id
            WHERE p.status = 'pending'
            ORDER BY p.proposed_date DESC
            LIMIT 5
        """)
        proposals = cursor.fetchall()
        for p in proposals:
            if p.get('event_date'):
                p['event_date'] = p['event_date'].strftime('%b %d, %Y')
        dashboard_data['recent_proposals'] = proposals

    except Exception as e:
        print(f"❌ DATABASE ERROR in admin_stats: {e}")
        return jsonify({"error": "Failed to fetch dashboard stats"}), 500
    finally:
        cursor.close()
        conn.close()
    
    return jsonify(dashboard_data)
@admin_bp.route("/events/<int:event_id>")
def event_details(event_id):
    """
    Displays a detailed view of a single event, including its description
    and a list of registered participants/volunteers.
    """
    conn = get_db_connection()
    if not conn:
        # If the database connection fails, it's a server error.
        abort(500, description="Database connection failed")
    
    cursor = conn.cursor(dictionary=True)

    # --- Query 1: Get the main event details ---
    # Fetches all the data needed for the {{ event.* }} placeholders
    event_query = """
        SELECT 
            e.event_id, e.title, e.description, e.event_date, e.event_time,
            e.location, e.status, e.volunteers_needed,
            COALESCE(CONCAT(u.first_name, ' ', u.last_name), 'Not Assigned') AS organizer_name
        FROM events e
        LEFT JOIN users u ON e.organizer_id = u.id
        WHERE e.event_id = %s;
    """
    cursor.execute(event_query, (event_id,))
    event = cursor.fetchone()

    # If no event is found with that ID, show a "Not Found" page.
    if event is None:
        cursor.close()
        conn.close()
        abort(404)

    # --- Query 2: Get the list of volunteers for the participants table ---
    # Fetches the data for the {% for p in participants %} loop
    participants_query = """
        SELECT 
            u.id,
            CONCAT(u.first_name, ' ', u.last_name) as name,
            u.email,
            vt.task_description,
            vt.status as task_status
        FROM volunteer_tasks vt
        JOIN users u ON vt.volunteer_id = u.id
        WHERE vt.event_id = %s
        ORDER BY u.first_name;
    """
    cursor.execute(participants_query, (event_id,))
    participants = cursor.fetchall()
    
    cursor.close()
    conn.close()

    # --- Format data for display ---
    # Create the 'full_datetime' variable that your template uses
    if event.get('event_date') and event.get('event_time'):
        event['full_datetime'] = f"{event['event_date'].strftime('%A, %B %d, %Y')} at {event['event_time']}"
    else:
        event['full_datetime'] = 'Date and time not set'

    # This is the final step: render the HTML page and send it the data
    return render_template("admin/event_details.html", event=event, participants=participants)
@admin_bp.route("/admin/update_proposal_status/<int:proposal_id>", methods=["POST"])
def update_proposal_status(proposal_id):
    data = request.get_json()
    new_status = data.get("status")   # "approved" or "rejected"

    if new_status not in ["approved", "rejected"]:
        return jsonify({"success": False, "message": "Invalid status"}), 400

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Update proposal table
    cursor.execute(
        "UPDATE event_proposals SET status=%s WHERE proposal_id=%s",
        (new_status, proposal_id)
    )
    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({"success": True, "message": f"Proposal {new_status} successfully!"})
#==================================================================
# In your admin blueprint file (e.g., routes/admin.py)

# from flask import Blueprint, render_template, session, redirect, url_for, jsonify
# from db import get_db_connection # Your function to connect to the DB

# admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

# ... (your other admin routes like dashboard, manage_user, etc.) ...

# NEW ROUTE 1: The Page Itself
@admin_bp.route("/notifications")
def notifications():
    """Renders the admin's notifications page."""
    if session.get("role") != "admin":
        return redirect(url_for("auth.login"))
    
    # The username can be passed for the navbar
    user = session.get("username", "Admin")
    return render_template("admin/notifications.html", user=user)


# --- API Routes required by your JavaScript ---

# NEW ROUTE 2: API to GET all notifications for the admin
@admin_bp.route("/api/notifications")
def get_admin_notifications():
    """API endpoint to fetch notifications for the logged-in admin."""
    # Security check: Ensure only the admin can access this
    if session.get("role") != "admin" or session.get("user_id") == 0:
        return jsonify({"error": "Unauthorized"}), 403

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Fetches all notifications for the admin (user_id = 0), newest first
    cursor.execute(
        "SELECT message, is_read, created_at FROM notifications WHERE user_id = %s ORDER BY created_at DESC",
        (session["user_id"],) # This will be 0 for the admin
    )
    notifications = cursor.fetchall()
    conn.close()
    
    return jsonify(notifications)


# NEW ROUTE 3: API to MARK all notifications as read
@admin_bp.route("/api/notifications/mark-read", methods=["POST"])
def mark_notifications_as_read():
    """API endpoint to mark all of the admin's notifications as read."""
    # Security check
    if session.get("role") != "admin" or session.get("user_id") != 0:
        return jsonify({"error": "Unauthorized"}), 403

    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Sets is_read to TRUE (1) for all unread (is_read=0) notifications for the admin
    cursor.execute(
        "UPDATE notifications SET is_read = 1 WHERE user_id = %s AND is_read = 0",
        (session["user_id"],)
    )
    conn.commit()
    conn.close()
    
    return jsonify({"success": True, "message": "Notifications marked as read."})
#==================================================================
# @admin_bp.route("/pending-events", methods=["GET"])
# def get_pending_events():
#     """
#     MODIFIED: Fetches ONLY pending proposals directly from the 'events' table.
#     """
#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)
    
#     # Simple query, no UNION, only gets what is needed for this page.
#     query = """
#         SELECT
#             e.event_id,
#             e.title,
#             e.event_date,
#             e.created_at AS proposed_date,
#             COALESCE(CONCAT(u.first_name, ' ', u.last_name), 'N/A') AS organizer_name
#         FROM events e
#         LEFT JOIN users u ON e.organizer_id = u.id
#         WHERE e.status = 'pending'
#         ORDER BY e.created_at DESC;
#     """
#     try:
#         cursor.execute(query)
#         events = cursor.fetchall()
        
#         # Format dates for better display
#         for event in events:
#             if isinstance(event["proposed_date"], datetime):
#                 event["proposed_date"] = event["proposed_date"].strftime("%b %d, %Y")
#             if isinstance(event["event_date"], datetime.date):
#                 event["event_date"] = event["event_date"].strftime("%b %d, %Y")
                
#     except Exception as e:
#         print(f"❌ DATABASE ERROR in get_pending_events: {e}")
#         return jsonify({"error": "Failed to fetch list"}), 500
#     finally:
#         cursor.close()
#         conn.close()

#     return jsonify({"events": events})


# @admin_bp.route("/events/<int:event_id>/action", methods=["POST"])
# def handle_event_action(event_id):
#     """
#     MODIFIED: Approves or rejects an event directly in the 'events' table.
#     """
#     data = request.get_json()
#     action = data.get("action") # Expects 'approve' or 'reject'

#     if action not in ['approve', 'reject']:
#         return jsonify({"error": "Invalid action specified."}), 400

#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)
#     try:
#         # Step 1: Get event details so we know who the organizer is for the notification
#         cursor.execute("SELECT title, organizer_id FROM events WHERE event_id = %s", (event_id,))
#         event = cursor.fetchone()

#         if not event:
#             return jsonify({"error": "Event not found."}), 404
        
#         organizer_id = event['organizer_id']
#         event_title = event['title']

#         # Step 2: Perform the requested action
#         if action == 'approve':
#             # Change status from 'pending' to 'upcoming'
#             cursor.execute("UPDATE events SET status = 'upcoming' WHERE event_id = %s", (event_id,))
#             message = f"Good news! Your event proposal for '{event_title}' has been approved."
        
#         elif action == 'reject':
#             # For rejection, we simply delete the pending event
#             cursor.execute("DELETE FROM events WHERE event_id = %s", (event_id,))
#             message = f"Regarding your proposal for '{event_title}', it was not approved at this time."

#         conn.commit()
        
#         # Step 3: Send a notification back to the organizer
#         # This assumes you have a create_notification function ready
#         if organizer_id:
#             create_notification(organizer_id, message, event_id)

#     except Exception as e:
#         conn.rollback()
#         print(f"❌ DATABASE ERROR in handle_event_action: {e}")
#         return jsonify({"error": "Database operation failed."}), 500
#     finally:
#         cursor.close()
#         conn.close()

#     return jsonify({"message": f"Event successfully {action}d."})
@admin_bp.route("/api/pending-events")
def get_pending_events():
    """
    API endpoint for admins to fetch all events that have a 'pending' status.
    It joins with the users table to get the name of the organizer who proposed the event.
    """
    # Optional: Add security check to ensure only admins can access this
    # if session.get("role") != "admin":
    #     return jsonify({"error": "Unauthorized access"}), 403

    conn = None
    try:
        conn = get_db_connection()
        # Use a dictionary cursor to get results as dictionaries
        cursor = conn.cursor(dictionary=True)

        # SQL query to select pending events and the organizer's name
        query = """
            SELECT 
                e.event_id,
                e.title,
                e.event_date,
                e.created_at AS proposed_date,
                CONCAT(u.first_name, ' ', u.last_name) AS organizer_name
            FROM 
                events e
            JOIN 
                users u ON e.organizer_id = u.id
            WHERE 
                e.status = 'pending'
            ORDER BY 
                e.created_at DESC;
        """
        
        cursor.execute(query)
        pending_events = cursor.fetchall()

        # Format datetime objects into strings for clean JSON serialization
        for event in pending_events:
            if isinstance(event.get("event_date"), date):
                event["event_date"] = event["event_date"].strftime("%Y-%m-%d")
            if isinstance(event.get("proposed_date"), datetime):
                event["proposed_date"] = event["proposed_date"].strftime("%Y-%m-%d %H:%M")

        return jsonify({"events": pending_events})

    except Exception as e:
        # Log the error for debugging purposes
        print(f"❌ DATABASE ERROR in get_pending_events: {e}")
        return jsonify({"error": "Failed to fetch pending events due to a server error."}), 500
    
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()


# --- Route 2: Approve or reject a specific event proposal ---

@admin_bp.route("/api/events/<int:event_id>/action", methods=["POST"])
def event_action(event_id):
    """
    API endpoint for an admin to approve or reject a pending event.
    Expects a JSON payload with an 'action' key ('approve' or 'reject').
    """
    # Optional: Add security check
    # if session.get("role") != "admin":
    #     return jsonify({"error": "Unauthorized access"}), 403
        
    data = request.get_json()
    if not data or "action" not in data:
        return jsonify({"error": "Missing 'action' in request body."}), 400

    action = data.get("action")
    new_status = ""

    # Determine the new status based on the action
    if action == "approve":
        new_status = "upcoming"  # Approved events become 'upcoming'
    elif action == "reject":
        new_status = "rejected" # Rejected events are marked as 'rejected'
    else:
        # Return an error if the action is invalid
        return jsonify({"error": "Invalid action. Must be 'approve' or 'reject'."}), 400

    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Update the event's status in the database
        cursor.execute(
            "UPDATE events SET status = %s WHERE event_id = %s AND status = 'pending'",
            (new_status, event_id)
        )

        # Check if any row was actually updated.
        # This prevents approving/rejecting an already-processed event.
        if cursor.rowcount == 0:
            conn.rollback() # Undo if no rows were changed
            return jsonify({"error": "Event not found or it is not in a pending state."}), 404

        # If the update was successful, commit the changes to the database
        conn.commit()
        
        return jsonify({
            "success": True, 
            "message": f"Event has been successfully {action}d."
        })

    except Exception as e:
        # If any error occurs, roll back the transaction
        if conn:
            conn.rollback()
        print(f"❌ DATABASE ERROR in event_action: {e}")
        return jsonify({"error": "Failed to update event status due to a server error."}), 500
    
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

