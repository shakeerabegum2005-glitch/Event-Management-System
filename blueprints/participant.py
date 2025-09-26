
# # from flask import Blueprint, render_template, session, redirect, url_for, jsonify, request, flash
# # from db import get_db_connection
# # from datetime import date, datetime, timedelta
# # import decimal
# # import json
# # from mysql.connector import Error 

# # from datetime import timedelta

# # # --- Blueprint Definition ---
# # participant_bp = Blueprint("participant", __name__, template_folder="templates/participant")


# # # --- Participant Dashboard Route ---
# # @participant_bp.route('/dashboard')
# # def dashboard():
# #     email = session.get("email")
# #     if not email:
# #         return redirect(url_for("auth.login"))

# #     conn = get_db_connection()
# #     cursor = conn.cursor(dictionary=True)

# #     cursor.execute("""
# #         SELECT e.* FROM events e
# #         JOIN participants p ON e.event_id = p.event_id
# #         WHERE p.email = %s
# #     """, (email,))
# #     registered_events = cursor.fetchall()

# #     cursor.close()
# #     conn.close()

# #     return render_template("participant/dashboard.html", registered_events=registered_events)




# # @participant_bp.route('/api/dashboard-data')
# # def api_dashboard_data():
# #     """
# #     API endpoint to fetch all necessary data for the participant dashboard.
# #     """
# #     if 'user_id' not in session:
# #         return jsonify({"error": "Not authenticated"}), 401
    
# #     user_id = session['user_id']
# #     conn = get_db_connection()
# #     if not conn:
# #         return jsonify({"error": "Database connection failed"}), 500

# #     try:
# #         cursor = conn.cursor(dictionary=True)

# #         # --- 1. STATS CARDS ---
# #         # Registered Events
# #         cursor.execute("SELECT COUNT(*) as count FROM participants WHERE user_id = %s", (user_id,))
# #         registered_count = cursor.fetchone()['count']

# #         # Events Attended
# #         cursor.execute("""
# #             SELECT COUNT(*) as count 
# #             FROM attendance a
# #             JOIN participants p ON a.participant_id = p.participant_id
# #             JOIN events e ON a.event_id = e.event_id
# #             WHERE p.user_id = %s AND a.status = 'attended'
# #         """, (user_id,))
# #         attended_count = cursor.fetchone()['count']

# #         # Total Past Events (user registered for, and already happened)
# #         cursor.execute("""
# #             SELECT COUNT(*) as count 
# #             FROM participants p
# #             JOIN events e ON p.event_id = e.event_id
# #             WHERE p.user_id = %s AND e.event_date < NOW()
# #         """, (user_id,))
# #         total_past_events = cursor.fetchone()['count']

# #         attendance_rate = (attended_count / total_past_events * 100) if total_past_events > 0 else 0

# #         print(f"DEBUG Attendance -> attended: {attended_count}, total_past: {total_past_events}, rate: {attendance_rate}")

# #         # --- 2. UPCOMING EVENTS LIST ---
# #                 # --- 2. UPCOMING EVENTS LIST ---
# #         cursor.execute("""
# #     SELECT e.event_id, e.title, e.event_date, e.location
# #     FROM events e
# #     WHERE e.event_date >= NOW()
# #     ORDER BY e.event_date ASC
# #     LIMIT 3
# # """)
# #         upcoming_events = cursor.fetchall()


# #         # --- 3. RECENT ATTENDANCE HISTORY LIST ---
# #         cursor.execute("""
# #             SELECT e.title, e.event_date, a.status 
# #             FROM participants p
# #             JOIN attendance a ON p.participant_id = a.participant_id
# #             JOIN events e ON a.event_id = e.event_id
# #             WHERE p.user_id = %s
# #             ORDER BY e.event_date DESC LIMIT 3
# #         """, (user_id,))
# #         recent_history = cursor.fetchall()
        
# #         # --- 4. CHARTS DATA ---
# #         # Monthly Attendance
# #         cursor.execute("""
# #             SELECT 
# #                 DATE_FORMAT(e.event_date, '%%b') as month, 
# #                 COUNT(*) as count
# #             FROM attendance a
# #             JOIN participants p ON a.participant_id = p.participant_id
# #             JOIN events e ON a.event_id = e.event_id
# #             WHERE 
# #                 p.user_id = %s 
# #                 AND a.status = 'attended'
# #                 AND e.event_date >= DATE_SUB(CURDATE(), INTERVAL 6 MONTH)
# #             GROUP BY YEAR(e.event_date), MONTH(e.event_date), month
# #             ORDER BY YEAR(e.event_date), MONTH(e.event_date)
# #         """, (user_id,))
# #         monthly_attendance_data = cursor.fetchall()

# #         # Event Categories
# #         cursor.execute("""
# #             SELECT 
# #                 COALESCE(e.category, 'Uncategorized') AS category, 
# #                 COUNT(*) as count
# #             FROM attendance a
# #             JOIN participants p ON a.participant_id = p.participant_id
# #             JOIN events e ON a.event_id = e.event_id
# #             WHERE 
# #                 p.user_id = %s 
# #                 AND a.status = 'attended'
# #             GROUP BY e.category
# #         """, (user_id,))
# #         category_data = cursor.fetchall()

# #         # Consolidate all data into a single JSON object
# #         dashboard_data = {
# #             "stats": {
# #                 "registeredEvents": registered_count,
# #                 "eventsAttended": attended_count,
# #                 "attendanceRate": round(attendance_rate, 2),  # keep 2 decimals
# #                 "achievements": 0  # Placeholder
# #             },
# #             "upcomingEvents": upcoming_events,
# #             "recentHistory": recent_history,
# #             "charts": {
# #                 "monthlyAttendance": monthly_attendance_data,
# #                 "categories": category_data
# #             }
# #         }
        
# #         # Convert date objects to strings
# #         for event in dashboard_data["upcomingEvents"]:
# #             event['event_date'] = event['event_date'].isoformat()
# #         for event in dashboard_data["recentHistory"]:
# #             event['event_date'] = event['event_date'].isoformat()

# #         return jsonify(dashboard_data)

# #     except Error as e:
# #         print(f"--- [DATABASE QUERY ERROR]: {e} ---")
# #         return jsonify({"error": "A database error occurred"}), 500
# #     finally:
# #         if conn.is_connected():
# #             cursor.close()
# #             conn.close()
# # @participant_bp.route("/attend_events")
# # def attend_events():
# #     participant_id = session.get("participant_id")   # 🔹 Reads logged-in participant id from session
# #     print(f"👉 Accessing /attend_events | participant_id from session = {participant_id}")

# #     conn = get_db_connection()
# #     cursor = conn.cursor(dictionary=True)

# #     query = """
# #     SELECT e.title AS event_name, 
# #            e.event_date, 
# #            e.event_time, 
# #            e.location
# #     FROM participants p
# #     JOIN events e ON p.event_id = e.event_id
# #     WHERE p.participant_id = %s
# #     """
# #     print(f"📝 Executing Query: {query} with participant_id={participant_id}")
# #     cursor.execute(query, (participant_id,))   # 🔹 Runs query for this participant only

# #     events = cursor.fetchall()
# #     print(f"✅ Query Result: {len(events)} event(s) found")
# #     if events:
# #         print(f"🔹 First Event: {events[0]}")

# #     cursor.close()
# #     conn.close()
# #     print("🔒 DB Connection closed")

# #     # 🔹 Render participant/attend_events.html and pass events list
# #     return render_template("participant/attend_events.html", events=events)




# # @participant_bp.route('/api/available-events')
# # def api_available_events():
# #     print("👉 Accessing /api/available-events")

# #     conn = get_db_connection()
# #     cursor = conn.cursor(dictionary=True)

# #     query = """
# #         SELECT e.event_id, e.title AS event_name, e.event_date, e.event_time, e.location
# #         FROM events e
# #         WHERE e.status = 'upcoming'
# #           AND e.event_date >= CURDATE()
# #     """
# #     print(f"📝 Executing Query: {query}")
# #     cursor.execute(query)

# #     events = cursor.fetchall()
# #     print(f"✅ Available Events Count: {len(events)}")

# #     # 🔹 Fix: Convert timedelta to string
# #     for ev in events:
# #         if isinstance(ev["event_time"], timedelta):
# #             # Format → HH:MM
# #             total_seconds = int(ev["event_time"].total_seconds())
# #             hours = total_seconds // 3600
# #             minutes = (total_seconds % 3600) // 60
# #             ev["event_time"] = f"{hours:02d}:{minutes:02d}"

# #         if hasattr(ev["event_date"], "strftime"):
# #             ev["event_date"] = ev["event_date"].strftime("%Y-%m-%d")

# #     if events:
# #         print(f"🔹 First Available Event After Fix: {events[0]}")

# #     cursor.close()
# #     conn.close()
# #     print("🔒 DB Connection closed")

# #     return jsonify(events)
# # # from mysql.connector import Error  # ✅ Add this at the top



# # @participant_bp.route('/register_events')
# # def register_events():
# #     """
# #     Renders the calendar view with all upcoming events.
# #     It marks events that the participant has already registered for.
# #     """
# #     if 'user_id' not in session:
# #         return redirect(url_for('auth.login')) # Redirect if not logged in

# #     participant_id = session['user_id']
# #     conn = get_db_connection()
# #     cursor = conn.cursor(dictionary=True)

# #     try:
# #         # 1. Get all upcoming events
# #         cursor.execute("""
# #             SELECT event_id, title, event_date, event_time, location
# #             FROM events
# #             WHERE status = 'upcoming' AND event_date >= CURDATE()
# #         """)
# #         all_events = cursor.fetchall()

# #         # 2. Get events this participant has already attended
# #         cursor.execute("SELECT event_id FROM attendance WHERE participant_id = %s", (participant_id,))
# #         attended_event_ids = {row['event_id'] for row in cursor.fetchall()}

# #         # 3. Add an 'is_registered' flag to each event
# #         for event in all_events:
# #             event['is_registered'] = event['event_id'] in attended_event_ids
# #             # Ensure time is JSON serializable
# #             if 'event_time' in event:
# #                  event['event_time'] = str(event['event_time'])


# #         # Convert events data to a JSON string to be safely embedded in HTML
# #         events_json = json.dumps(all_events, default=str)

# #     finally:
# #         cursor.close()
# #         conn.close()

# #     return render_template('participant/register_events.html', events_json=events_json)


# # @participant_bp.route('/register_and_attend', methods=['POST'])
# # def register_and_attend():
# #     """
# #     API endpoint to register and mark a participant as 'attended' for an event.
# #     This is called via Fetch/AJAX from the calendar modal.
# #     """
# #     if 'user_id' not in session:
# #         return jsonify({'status': 'error', 'message': 'User not authenticated'}), 401

# #     data = request.get_json()
# #     event_id = data.get('event_id')
# #     participant_id = session['user_id']

# #     if not event_id:
# #         return jsonify({'status': 'error', 'message': 'Event ID is missing'}), 400

# #     conn = get_db_connection()
# #     cursor = conn.cursor()

# #     try:
# #         # Check if already registered to prevent duplicates
# #         cursor.execute(
# #             "SELECT attendance_id FROM attendance WHERE participant_id = %s AND event_id = %s",
# #             (participant_id, event_id)
# #         )
# #         if cursor.fetchone():
# #             return jsonify({'status': 'error', 'message': 'Already registered for this event'}), 409

# #         # Insert a new attendance record
# #         cursor.execute(
# #             """
# #             INSERT INTO attendance (participant_id, event_id, status)
# #             VALUES (%s, %s, 'attended')
# #             """,
# #             (participant_id, event_id)
# #         )
# #         conn.commit()
# #         return jsonify({'status': 'success'})

# #     except mysql.connector.Error as err:
# #         conn.rollback()
# #         return jsonify({'status': 'error', 'message': f'Database error: {err}'}), 500
# #     finally:
# #         cursor.close()
# #         conn.close()


# # @participant_bp.route('/attendance-history')
# # def attendance_history():
# #     """
# #     Displays a list of all events the participant has attended.
# #     """
# #     if 'user_id' not in session:
# #         return redirect(url_for('auth.login'))

# #     participant_id = session['user_id']
# #     history_data = []
    
# #     conn = get_db_connection()
# #     cursor = conn.cursor(dictionary=True)

# #     try:
# #         # Query to get event details for each attendance record
# #         cursor.execute("""
# #             SELECT 
# #                 e.event_id, 
# #                 e.title, 
# #                 e.event_date, 
# #                 e.location,
# #                 a.status
# #             FROM attendance a
# #             JOIN events e ON a.event_id = e.event_id
# #             WHERE a.participant_id = %s
# #             ORDER BY e.event_date DESC
# #         """, (participant_id,))
# #         history_data = cursor.fetchall()
        
# #         # In a real app, you would also check if feedback was given
# #         for item in history_data:
# #             item['feedback_given'] = False # Placeholder logic

# #     finally:
# #         cursor.close()
# #         conn.close()

# #     # Assuming you get participant's name from session as well
# #     participant_name = session.get('user_name', 'Participant')

# #     return render_template(
# #         'participant/attendance_history.html', 
# #         history=history_data, 
# #         participant_name=participant_name
# from flask import Blueprint, render_template, session, redirect, url_for, jsonify, request
# from db import get_db_connection  # Assuming your db connection function is in a file named db.py
# from datetime import date, datetime, timedelta
# import json
# from mysql.connector import Error

# # --- Blueprint Definition ---
# participant_bp = Blueprint("participant", __name__, template_folder="templates")

# # --- Helper for JSON Serialization ---
# def json_serial(obj):
#     """JSON serializer for objects not serializable by default json code"""
#     if isinstance(obj, (datetime, date)):
#         return obj.isoformat()
#     if isinstance(obj, timedelta):
#         total_seconds = int(obj.total_seconds())
#         hours, remainder = divmod(total_seconds, 3600)
#         minutes, _ = divmod(remainder, 60)
#         return f'{hours:02}:{minutes:02}'
#     raise TypeError(f"Type {type(obj)} not serializable")

# # --- Participant Routes ---

# @participant_bp.route('/dashboard')
# def dashboard():
#     if 'user_id' not in session:
#         return redirect(url_for("auth.login"))
#     return render_template("participant/dashboard.html")

# @participant_bp.route("/register_events")
# def register_events():
#     user_id = session.get("user_id")
#     if not user_id:
#         return redirect(url_for("auth.login"))

#     conn = get_db_connection()
#     events = []
#     try:
#         cursor = conn.cursor(dictionary=True)
#         query = """
#             SELECT
#                 e.event_id, e.title, e.event_date, e.event_time, e.location,
#                 CASE WHEN a.participant_id IS NOT NULL THEN 1 ELSE 0 END AS is_registered
#             FROM events e
#             LEFT JOIN attendance a ON e.event_id = a.event_id AND a.participant_id = %s
#             WHERE e.status = 'upcoming' AND e.event_date >= CURDATE()
#             ORDER BY e.event_date, e.event_time
#         """
#         cursor.execute(query, (user_id,))
#         events = cursor.fetchall()
#     except Error as e:
#         print(f"ERROR fetching upcoming events: {e}")
#         events = []
#     finally:
#         if conn and conn.is_connected():
#             cursor.close()
#             conn.close()

#     events_json = json.dumps(events, default=json_serial)
#     return render_template("participant/register_events.html", events_json=events_json)

# # ✅ === THIS IS THE ROUTE WITH DEBUGGING STATEMENTS === ✅
# # @participant_bp.route("/register_and_attend", methods=['POST'])
# # def register_and_attend():
# #     """
# #     API endpoint for the 'Attend Event' button.
# #     Records the participant's attendance for a given event.
# #     """
# #     print("\n--- [DEBUG] Received request for /register_and_attend ---")

# #     user_id = session.get("user_id")
# #     if not user_id:
# #         print("--- [DEBUG] ERROR: No user_id in session. Aborting. ---")
# #         return jsonify({"status": "error", "message": "User not logged in"}), 401
    
# #     print(f"--- [DEBUG] User ID from session: {user_id} ---")

# #     data = request.get_json()
# #     if not data:
# #         print("--- [DEBUG] ERROR: No JSON data received from the request. ---")
# #         return jsonify({"status": "error", "message": "Invalid request format"}), 400

# #     event_id = data.get('event_id')
# #     if not event_id:
# #         print("--- [DEBUG] ERROR: 'event_id' not found in the received JSON data. ---")
# #         return jsonify({"status": "error", "message": "Event ID is missing"}), 400

# #     print(f"--- [DEBUG] Event ID from request: {event_id} ---")

# #     conn = get_db_connection()
# #     try:
# #         cursor = conn.cursor()
        
# #         att_query = """
# #             INSERT IGNORE INTO attendance (participant_id, event_id, status)
# #             VALUES (%s, %s, 'attended')
# #         """
# #         print(f"--- [DEBUG] Executing SQL: {att_query} with values ({user_id}, {event_id}) ---")
        
# #         cursor.execute(att_query, (user_id, event_id))
# #         conn.commit()

# #         print("--- [DEBUG] SUCCESS: Database commit was successful. ---")
# #         return jsonify({"status": "success", "message": "Attendance recorded"})

# #     except Error as e:
# #         print(f"--- [DEBUG] DATABASE ERROR: {e} ---") # This will print the exact MySQL error
# #         conn.rollback()
# #         return jsonify({"status": "error", "message": "A database error occurred"}), 500
# #     finally:
# #         if conn and conn.is_connected():
# #             print("--- [DEBUG] Closing database connection. ---")
# #             cursor.close()
# #             conn.close()
# # In your participant.py file, replace the old function with this one.

# @participant_bp.route("/register_and_attend", methods=['POST'])
# def register_and_attend():
#     """
#     API endpoint for the 'Attend Event' button.
#     Finds the correct participant_id from the user_id, then records attendance.
#     """
#     print("\n--- [DEBUG] Received request for /register_and_attend ---")

#     user_id = session.get("user_id")
#     if not user_id:
#         print("--- [DEBUG] ERROR: No user_id in session. ---")
#         return jsonify({"status": "error", "message": "User not logged in"}), 401
    
#     print(f"--- [DEBUG] User ID from session: {user_id} ---")

#     data = request.get_json()
#     event_id = data.get('event_id')
#     if not event_id:
#         print("--- [DEBUG] ERROR: 'event_id' not found in request. ---")
#         return jsonify({"status": "error", "message": "Event ID is missing"}), 400

#     print(f"--- [DEBUG] Event ID from request: {event_id} ---")

#     conn = get_db_connection()
#     try:
#         cursor = conn.cursor(dictionary=True)
        
#         # --- ✅ STEP 1: Find the correct participant_id from the user_id ---
#         cursor.execute("SELECT participant_id FROM participants WHERE user_id = %s", (user_id,))
#         participant_record = cursor.fetchone()

#         if not participant_record:
#             print(f"--- [DEBUG] CRITICAL ERROR: No participant profile found for user_id: {user_id} ---")
#             conn.rollback()
#             return jsonify({"status": "error", "message": "Participant profile not found."}), 404
            
#         participant_id_to_insert = participant_record['participant_id']
#         print(f"--- [DEBUG] Found participant_id {participant_id_to_insert} for user_id {user_id} ---")

#         # --- ✅ STEP 2: Use the correct participant_id to insert the record ---
#         att_query = """
#             INSERT IGNORE INTO attendance (participant_id, event_id, status)
#             VALUES (%s, %s, 'attended')
#         """
#         print(f"--- [DEBUG] Executing SQL with correct participant_id: ({participant_id_to_insert}, {event_id}) ---")
        
#         # Note: cursor must be created without dictionary=True for insert/update
#         cursor_insert = conn.cursor()
#         cursor_insert.execute(att_query, (participant_id_to_insert, event_id))
#         conn.commit()
#         cursor_insert.close()

#         print("--- [DEBUG] SUCCESS: Database commit was successful. ---")
#         return jsonify({"status": "success", "message": "Attendance recorded"})

#     except Error as e:
#         print(f"--- [DEBUG] DATABASE ERROR: {e} ---")
#         conn.rollback()
#         return jsonify({"status": "error", "message": "A database error occurred"}), 500
#     finally:
#         if conn and conn.is_connected():
#             print("--- [DEBUG] Closing database connection. ---")
#             cursor.close()
#             conn.close()
# # @participant_bp.route('/attendance-history')
# # def attendance_history():
# #     user_id = session.get('user_id')
# #     if not user_id:
# #         return redirect(url_for('auth.login'))

# #     conn = get_db_connection()
# #     history = []
# #     participant_name = session.get('user_name', 'Participant')
    
# #     try:
# #         cursor = conn.cursor(dictionary=True)
# #         query = """
# #             SELECT
# #                 e.event_id, e.title, e.event_date, e.location, a.status,
# #                 CASE WHEN f.id IS NOT NULL THEN 1 ELSE 0 END AS feedback_given
# #             FROM attendance a
# #             JOIN events e ON a.event_id = e.event_id
# #             LEFT JOIN feedback f ON a.participant_id = f.volunteer_id AND a.event_id = f.event_id
# #             WHERE a.participant_id = %s
# #             ORDER BY e.event_date DESC;
# #         """
# #         cursor.execute(query, (user_id,))
# #         history = cursor.fetchall()
# #     except Error as e:
# #         print(f"DATABASE QUERY ERROR in attendance_history: {e}")
# #     finally:
# #         if conn and conn.is_connected():
# #             cursor.close()
# #             conn.close()

# #     return render_template(
# #         "participant/attendance_history.html",
# #         history=history,
# #         participant_name=participant_name
# #     )
# # In your participant.py file, replace the old function with this one.

# @participant_bp.route('/attendance-history')
# def attendance_history():
#     """
#     Renders the attendance history page by fetching data from the database.
#     """
#     user_id = session.get('user_id')
#     if not user_id:
#         return redirect(url_for('auth.login'))

#     conn = get_db_connection()
#     history = []
#     participant_name = session.get('user_name', 'Participant')
    
#     try:
#         cursor = conn.cursor(dictionary=True)
        
#         # ✅ --- THIS IS THE CORRECTED QUERY --- ✅
#         # It now correctly joins participants to attendance to find the right records.
#         query = """
#             SELECT
#                 e.event_id, 
#                 e.title, 
#                 e.event_date, 
#                 e.location,
#                 a.status,
#                 -- We still check for feedback using the user_id
#                 CASE WHEN f.id IS NOT NULL THEN 1 ELSE 0 END AS feedback_given
#             FROM participants p
#             JOIN attendance a ON p.participant_id = a.participant_id
#             JOIN events e ON a.event_id = e.event_id
#             LEFT JOIN feedback f ON p.user_id = f.volunteer_id AND e.event_id = f.event_id
#             WHERE p.user_id = %s  -- The WHERE clause now correctly checks the user_id
#             ORDER BY e.event_date DESC;
#         """
        
#         cursor.execute(query, (user_id,))
#         history = cursor.fetchall()
        
#     except Error as e:
#         print(f"DATABASE QUERY ERROR in attendance_history: {e}")
#     finally:
#         if conn and conn.is_connected():
#             cursor.close()
#             conn.close()

#     return render_template(
#         "participant/attendance_history.html",
#         history=history,
#         participant_name=participant_name
#     )

# # ... (keep your api_dashboard_data route as is) ...
# @participant_bp.route('/api/dashboard-data')
# def api_dashboard_data():
#     if 'user_id' not in session:
#         return jsonify({"error": "Not authenticated"}), 401
    
#     user_id = session['user_id']
#     conn = get_db_connection()
#     try:
#         cursor = conn.cursor(dictionary=True)
#         # Your queries for the dashboard...
#         cursor.execute("SELECT COUNT(*) as count FROM attendance WHERE participant_id = %s", (user_id,))
#         registered_count = cursor.fetchone()['count']
        
#         cursor.execute("SELECT COUNT(*) as count FROM attendance WHERE participant_id = %s AND status = 'attended'", (user_id,))
#         attended_count = cursor.fetchone()['count']
        
#         attendance_rate = (attended_count / registered_count * 100) if registered_count > 0 else 0

#         cursor.execute("""
#             SELECT e.event_id, e.title, e.event_date, e.location
#             FROM events e
#             JOIN attendance a ON e.event_id = a.event_id
#             WHERE a.participant_id = %s AND e.event_date >= CURDATE()
#             ORDER BY e.event_date ASC LIMIT 3
#         """, (user_id,))
#         upcoming_events = cursor.fetchall()

#         cursor.execute("""
#             SELECT e.title, e.event_date, a.status 
#             FROM attendance a
#             JOIN events e ON a.event_id = e.event_id
#             WHERE a.participant_id = %s
#             ORDER BY e.event_date DESC LIMIT 3
#         """, (user_id,))
#         recent_history = cursor.fetchall()

#         dashboard_data = {
#             "stats": {
#                 "registeredEvents": registered_count,
#                 "eventsAttended": attended_count,
#                 "attendanceRate": round(attendance_rate, 2),
#             },
#             "upcomingEvents": upcoming_events,
#             "recentHistory": recent_history,
#         }
        
#         return jsonify(dashboard_data)

#     except Error as e:
#         print(f"DATABASE QUERY ERROR in api_dashboard_data: {e}")
#         return jsonify({"error": "A database error occurred"}), 500
#     finally:
#         if conn and conn.is_connected():
#             cursor.close()
#             conn.close()
# #     )
from flask import Blueprint, render_template, session, redirect, url_for, jsonify, request
from db import get_db_connection  # Assuming your db connection function is in a file named db.py
from datetime import date, datetime, timedelta
import json
from mysql.connector import Error

# --- Blueprint Definition ---
participant_bp = Blueprint("participant", __name__, template_folder="templates")

# --- Helper for JSON Serialization ---
def json_serial(obj):
    """JSON serializer for objects not serializable by default json code"""
    if isinstance(obj, (datetime, date)):
        return obj.isoformat()
    if isinstance(obj, timedelta):
        # Format timedelta (from a TIME column) into a HH:MM string
        total_seconds = int(obj.total_seconds())
        hours, remainder = divmod(total_seconds, 3600)
        minutes, _ = divmod(remainder, 60)
        return f'{hours:02}:{minutes:02}'
    raise TypeError(f"Type {type(obj)} not serializable")

# --- Participant Routes ---

@participant_bp.route('/dashboard')
def dashboard():
    """Renders the main participant dashboard page."""
    if 'user_id' not in session:
        return redirect(url_for("auth.login"))
    # The dashboard template uses the API endpoint below to fetch its data
    return render_template("participant/dashboard.html")

@participant_bp.route("/register_events")
def register_events():
    """
    Fetches ALL upcoming events for the calendar view and checks if the
    current participant has already attended each one.
    """
    user_id = session.get("user_id")
    if not user_id:
        return redirect(url_for("auth.login"))

    conn = get_db_connection()
    events = []
    try:
        cursor = conn.cursor(dictionary=True)
        # This query uses a LEFT JOIN to check the attendance table for existing records.
        query = """
            SELECT
                e.event_id, e.title, e.event_date, e.event_time, e.location,
                CASE WHEN a.participant_id IS NOT NULL THEN 1 ELSE 0 END AS is_registered
            FROM events e
            LEFT JOIN attendance a ON e.event_id = a.event_id AND a.participant_id = %s
            WHERE e.status = 'upcoming' AND e.event_date >= CURDATE()
            ORDER BY e.event_date, e.event_time
        """
        cursor.execute(query, (user_id,))
        events = cursor.fetchall()

    except Error as e:
        print(f"ERROR fetching upcoming events: {e}")
        events = []
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

    events_json = json.dumps(events, default=json_serial)
    return render_template("participant/register_events.html", events_json=events_json)

@participant_bp.route("/register_and_attend", methods=['POST'])
def register_and_attend():
    """
    API endpoint for the 'Attend Event' button.
    Finds the correct participant_id from the user_id, then records attendance.
    """
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"status": "error", "message": "User not logged in"}), 401
    
    data = request.get_json()
    event_id = data.get('event_id')
    if not event_id:
        return jsonify({"status": "error", "message": "Event ID is missing"}), 400

    conn = get_db_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        
        # ✅ STEP 1: Find the correct participant_id from the user_id. This is the critical fix.
        cursor.execute("SELECT participant_id FROM participants WHERE user_id = %s", (user_id,))
        participant_record = cursor.fetchone()

        # If no participant profile exists for this logged-in user, we cannot proceed.
        if not participant_record:
            print(f"CRITICAL ERROR: No participant profile found for user_id: {user_id}")
            return jsonify({"status": "error", "message": "Participant profile not found."}), 404
            
        participant_id_to_insert = participant_record['participant_id']

        # ✅ STEP 2: Use the correct participant_id to insert the attendance record.
        att_query = """
            INSERT IGNORE INTO attendance (participant_id, event_id, status)
            VALUES (%s, %s, 'attended')
        """
        
        # Create a new cursor without dictionary=True for insert operations
        insert_cursor = conn.cursor()
        insert_cursor.execute(att_query, (participant_id_to_insert, event_id))
        conn.commit()
        insert_cursor.close()

        return jsonify({"status": "success", "message": "Attendance recorded"})

    except Error as e:
        print(f"DATABASE ERROR in register_and_attend: {e}")
        conn.rollback()
        return jsonify({"status": "error", "message": "A database error occurred"}), 500
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

@participant_bp.route('/attendance-history')
def attendance_history():
    """
    Renders the attendance history page by fetching data from the database.
    """
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('auth.login'))

    conn = get_db_connection()
    history = []
    participant_name = session.get('user_name', 'Participant')
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        # ✅ This query now correctly joins through the participants table to find records by user_id.
        query = """
            SELECT
                e.event_id, e.title, e.event_date, e.location, a.status,
                CASE WHEN f.id IS NOT NULL THEN 1 ELSE 0 END AS feedback_given
            FROM participants p
            JOIN attendance a ON p.participant_id = a.participant_id
            JOIN events e ON a.event_id = e.event_id
            LEFT JOIN feedback f ON p.user_id = f.volunteer_id AND e.event_id = f.event_id
            WHERE p.user_id = %s
            ORDER BY e.event_date DESC;
        """
        cursor.execute(query, (user_id,))
        history = cursor.fetchall()
        
    except Error as e:
        print(f"DATABASE QUERY ERROR in attendance_history: {e}")
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

    return render_template(
        "participant/attendance_history.html",
        history=history,
        participant_name=participant_name
    )

# @participant_bp.route('/api/dashboard-data')
# def api_dashboard_data():
#     """
#     API endpoint to fetch all necessary data for the participant dashboard via AJAX.
#     """
#     if 'user_id' not in session:
#         return jsonify({"error": "Not authenticated"}), 401
    
#     user_id = session['user_id']
#     conn = get_db_connection()
#     try:
#         cursor = conn.cursor(dictionary=True)

#         # Correctly joins through participants table to get accurate counts
#         cursor.execute("""
#             SELECT COUNT(*) as count FROM attendance a
#             JOIN participants p ON a.participant_id = p.participant_id
#             WHERE p.user_id = %s
#         """, (user_id,))
#         registered_count = cursor.fetchone()['count']
        
#         cursor.execute("""
#             SELECT COUNT(*) as count FROM attendance a
#             JOIN participants p ON a.participant_id = p.participant_id
#             WHERE p.user_id = %s AND a.status = 'attended'
#         """, (user_id,))
#         attended_count = cursor.fetchone()['count']
        
#         attendance_rate = (attended_count / registered_count * 100) if registered_count > 0 else 0

#         # Fetches upcoming events the user has attended
#         cursor.execute("""
#             SELECT e.event_id, e.title, e.event_date, e.location
#             FROM events e
#             JOIN attendance a ON e.event_id = a.event_id
#             JOIN participants p ON a.participant_id = p.participant_id
#             WHERE p.user_id = %s AND e.event_date >= CURDATE()
#             ORDER BY e.event_date ASC LIMIT 3
#         """, (user_id,))
#         upcoming_events = cursor.fetchall()

#         # Fetches recent history
#         cursor.execute("""
#             SELECT e.title, e.event_date, a.status 
#             FROM attendance a
#             JOIN events e ON a.event_id = e.event_id
#             JOIN participants p ON a.participant_id = p.participant_id
#             WHERE p.user_id = %s
#             ORDER BY e.event_date DESC LIMIT 3
#         """, (user_id,))
#         recent_history = cursor.fetchall()

#         dashboard_data = {
#             "stats": {
#                 "registeredEvents": registered_count,
#                 "eventsAttended": attended_count,
#                 "attendanceRate": round(attendance_rate, 2),
#             },
#             "upcomingEvents": upcoming_events,
#             "recentHistory": recent_history,
#         }
        
#         return jsonify(dashboard_data, default=json_serial)

#     except Error as e:
#         print(f"DATABASE QUERY ERROR in api_dashboard_data: {e}")
#         return jsonify({"error": "A database error occurred"}), 500
#     finally:
#         if conn and conn.is_connected():
#             cursor.close()
#             conn.close()
# # In participant.py, replace the old api_dashboard_data function with this one.

# @participant_bp.route('/api/dashboard-data')
# def api_dashboard_data():
#     """
#     API endpoint to fetch all necessary data for the participant dashboard via AJAX.
#     """
#     if 'user_id' not in session:
#         return jsonify({"error": "Not authenticated"}), 401
    
#     user_id = session['user_id']
#     conn = get_db_connection()
#     try:
#         cursor = conn.cursor(dictionary=True)

#         # Correctly joins through participants table to get accurate counts
#         cursor.execute("""
#             SELECT COUNT(*) as count FROM attendance a
#             JOIN participants p ON a.participant_id = p.participant_id
#             WHERE p.user_id = %s
#         """, (user_id,))
#         registered_count = cursor.fetchone()['count']
        
#         cursor.execute("""
#             SELECT COUNT(*) as count FROM attendance a
#             JOIN participants p ON a.participant_id = p.participant_id
#             WHERE p.user_id = %s AND a.status = 'attended'
#         """, (user_id,))
#         attended_count = cursor.fetchone()['count']
        
#         attendance_rate = (attended_count / registered_count * 100) if registered_count > 0 else 0

#         # Fetches upcoming events the user is registered for
#         cursor.execute("""
#             SELECT e.event_id, e.title, e.event_date, e.location
#             FROM events e
#             JOIN attendance a ON e.event_id = a.event_id
#             JOIN participants p ON a.participant_id = p.participant_id
#             WHERE p.user_id = %s AND e.event_date >= CURDATE()
#             ORDER BY e.event_date ASC LIMIT 3
#         """, (user_id,))
#         upcoming_events = cursor.fetchall()

#         # Fetches recent history
#         cursor.execute("""
#             SELECT e.title, e.event_date, a.status 
#             FROM attendance a
#             JOIN events e ON a.event_id = e.event_id
#             JOIN participants p ON a.participant_id = p.participant_id
#             WHERE p.user_id = %s
#             ORDER BY e.event_date DESC LIMIT 3
#         """, (user_id,))
#         recent_history = cursor.fetchall()

#         # ✅ CORRECTED PART: Manually format dates before creating the final dictionary
#         for event in upcoming_events:
#             event['event_date'] = event['event_date'].isoformat()
        
#         for event in recent_history:
#             event['event_date'] = event['event_date'].isoformat()
            
#         dashboard_data = {
#             "stats": {
#                 "registeredEvents": registered_count,
#                 "eventsAttended": attended_count,
#                 "attendanceRate": round(attendance_rate, 2),
#             },
#             "upcomingEvents": upcoming_events,
#             "recentHistory": recent_history,
#         }
        
#         # ✅ The return statement is now correct
#         return jsonify(dashboard_data)

#     except Error as e:
#         print(f"DATABASE QUERY ERROR in api_dashboard_data: {e}")
#         return jsonify({"error": "A database error occurred"}), 500
#     finally:
#         if conn and conn.is_connected():
#             cursor.close()
#             conn.close()            
# In your participant.py file, replace the old api_dashboard_data function with this one.

@participant_bp.route('/api/dashboard-data')
def api_dashboard_data():
    """
    API endpoint to fetch all necessary data for the participant dashboard via AJAX.
    """
    if 'user_id' not in session:
        return jsonify({"error": "Not authenticated"}), 401
    
    user_id = session['user_id']
    conn = get_db_connection()
    try:
        cursor = conn.cursor(dictionary=True)

        # --- 1. STATS ---
        cursor.execute("""
            SELECT COUNT(*) as count FROM attendance a
            JOIN participants p ON a.participant_id = p.participant_id
            WHERE p.user_id = %s
        """, (user_id,))
        registered_count = cursor.fetchone()['count']
        
        cursor.execute("""
            SELECT COUNT(*) as count FROM attendance a
            JOIN participants p ON a.participant_id = p.participant_id
            WHERE p.user_id = %s AND a.status = 'attended'
        """, (user_id,))
        attended_count = cursor.fetchone()['count']
        
        attendance_rate = (attended_count / registered_count * 100) if registered_count > 0 else 0

        # --- 2. UPCOMING EVENTS ---
        cursor.execute("""
            SELECT e.event_id, e.title, e.event_date, e.location
            FROM events e
            JOIN attendance a ON e.event_id = a.event_id
            JOIN participants p ON a.participant_id = p.participant_id
            WHERE p.user_id = %s AND e.event_date >= CURDATE()
            ORDER BY e.event_date ASC LIMIT 3
        """, (user_id,))
        upcoming_events = cursor.fetchall()

        # --- 3. RECENT HISTORY ---
        cursor.execute("""
            SELECT e.title, e.event_date, a.status 
            FROM attendance a
            JOIN events e ON a.event_id = e.event_id
            JOIN participants p ON a.participant_id = p.participant_id
            WHERE p.user_id = %s
            ORDER BY e.event_date DESC LIMIT 3
        """, (user_id,))
        recent_history = cursor.fetchall()

        # --- 4. CHARTS DATA (This part was missing from the final response) ---
        # Monthly Attendance
        cursor.execute("""
            SELECT 
                DATE_FORMAT(e.event_date, '%b') as month, 
                COUNT(*) as count
            FROM attendance a
            JOIN participants p ON a.participant_id = p.participant_id
            JOIN events e ON a.event_id = e.event_id
            WHERE 
                p.user_id = %s AND a.status = 'attended'
                AND e.event_date >= DATE_SUB(CURDATE(), INTERVAL 6 MONTH)
            GROUP BY YEAR(e.event_date), MONTH(e.event_date), month
            ORDER BY YEAR(e.event_date), MONTH(e.event_date)
        """, (user_id,))
        monthly_attendance_data = cursor.fetchall()

        # Event Categories
        cursor.execute("""
            SELECT 
                COALESCE(e.category, 'Uncategorized') AS category, 
                COUNT(*) as count
            FROM attendance a
            JOIN participants p ON a.participant_id = p.participant_id
            JOIN events e ON a.event_id = e.event_id
            WHERE p.user_id = %s AND a.status = 'attended'
            GROUP BY e.category
        """, (user_id,))
        category_data = cursor.fetchall()

        # --- Manually format dates before creating the final dictionary ---
        for event in upcoming_events:
            event['event_date'] = event['event_date'].isoformat()
        
        for event in recent_history:
            event['event_date'] = event['event_date'].isoformat()
            
        # --- Build the final data object, NOW INCLUDING THE CHARTS DATA ---
        dashboard_data = {
            "stats": {
                "registeredEvents": registered_count,
                "eventsAttended": attended_count,
                "attendanceRate": round(attendance_rate, 2),
            },
            "upcomingEvents": upcoming_events,
            "recentHistory": recent_history,
            # ✅ THIS IS THE KEY FIX ✅
            "charts": {
                "monthlyAttendance": monthly_attendance_data,
                "categories": category_data
            }
        }
        
        return jsonify(dashboard_data)

    except Error as e:
        print(f"DATABASE QUERY ERROR in api_dashboard_data: {e}")
        return jsonify({"error": "A database error occurred"}), 500
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()