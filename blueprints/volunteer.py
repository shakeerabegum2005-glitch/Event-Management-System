


from flask import Blueprint, render_template, session, redirect, url_for, jsonify, request, flash
from db import get_db_connection
from datetime import date
from mysql.connector import Error

# Define the blueprint for all volunteer-related routes
volunteer_bp = Blueprint("volunteer", __name__, url_prefix='/volunteer', template_folder="templates/volunteer")

# =============================================================================
# PAGE RENDERING ROUTES (These return full HTML pages)
# =============================================================================
@volunteer_bp.route("/register_prompt/<int:event_id>")
# @login_required # It's good practice to protect this route
def become_volunteer_prompt(event_id):
    """Displays the page asking the user if they want to become a volunteer."""
    return render_template("volunteer/become_volunteer.html")


# @volunteer_bp.route("/apply", methods=["GET", "POST"])
# # @login_required # Protect this route as well
# def apply_form():
#     """Displays and processes the volunteer application form."""
#     user_id = session.get('user_id')
#     if not user_id:
#         flash("You must be logged in to register as a volunteer.", "warning")
#         return redirect(url_for('auth.login'))
        
#     if request.method == "POST":
#         skills = request.form.get("skills")
#         availability = ", ".join(request.form.getlist("availability"))
        
#         conn = None
#         try:
#             conn = get_db_connection()
#             cursor = conn.cursor(dictionary=True)
            
#             cursor.execute("SELECT first_name, last_name, email, phone FROM users WHERE id = %s", (user_id,))
#             user = cursor.fetchone()
            
#             if not user:
#                 flash("Error: Your user profile could not be found.", "danger")
#                 return redirect(url_for('main.user_dashboard'))

#             # --- DATABASE TRANSACTION ---
#             cursor.execute("UPDATE users SET role = 'volunteer' WHERE id = %s", (user_id,))
            
#             sql = "INSERT INTO volunteers (user_id, name, email, phone, skills, availability, status) VALUES (%s, %s, %s, %s, %s, %s, %s)"
#             full_name = f"{user['first_name']} {user['last_name']}"
#             values = (user_id, full_name, user['email'], user['phone'], skills, availability, 'active')
#             cursor.execute(sql, values)
            
#             new_volunteer_id = cursor.lastrowid
#             conn.commit()

#             # --- CRITICAL: UPDATE THE SESSION ---
#             session['role'] = 'volunteer'
#             session['volunteer_id'] = new_volunteer_id
#             session['volunteer_name'] = full_name
            
#             flash("Congratulations! You are now registered as a volunteer.", "success")
#             return redirect(url_for("volunteer.volunteer_dashboard"))

#         except Error as e:
#             if conn: conn.rollback()
#             print(f"DATABASE ERROR during volunteer application: {e}")
#             flash("An error occurred while processing your application. Please try again.", "danger")
#         finally:
#             if conn and conn.is_connected():
#                 cursor.close()
#                 conn.close()

#     return render_template("volunteer/volunteer_application.html")
# In your blueprints/volunteer.py file

@volunteer_bp.route("/apply", methods=["GET", "POST"])
# @login_required 
def apply_form():
    user_id = session.get('user_id')
    if not user_id:
        flash("You must be logged in to register as a volunteer.", "warning")
        return redirect(url_for('auth.login'))
        
    if request.method == "POST":
        skills = request.form.get("skills")
        availability = ", ".join(request.form.getlist("availability"))
        
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            
            cursor.execute("SELECT first_name, last_name, email, phone FROM users WHERE id = %s", (user_id,))
            user = cursor.fetchone()
            
            if not user:
                flash("Error: Your user profile could not be found.", "danger")
                return redirect(url_for('main.user_dashboard'))

            # --- DATABASE TRANSACTION ---
            cursor.execute("UPDATE users SET role = 'volunteer' WHERE id = %s", (user_id,))
            
            # --- THIS IS THE CORRECTED PART ---

            # The new SQL command no longer mentions 'status'
            sql = "INSERT INTO volunteers (user_id, name, email, phone, skills, availability) VALUES (%s, %s, %s, %s, %s, %s)"
            
            full_name = f"{user['first_name']} {user['last_name']}"
            
            # The new values tuple no longer includes 'active'
            values = (user_id, full_name, user['email'], user['phone'], skills, availability)
            
            cursor.execute(sql, values)
            
            new_volunteer_id = cursor.lastrowid
            conn.commit()

            # --- UPDATE THE SESSION (this part is the same and correct) ---
            session['role'] = 'volunteer'
            session['volunteer_id'] = new_volunteer_id
            session['volunteer_name'] = full_name
            
            flash("Congratulations! You are now registered as a volunteer.", "success")
            return redirect(url_for("volunteer.volunteer_dashboard"))

        except Error as e:
            if conn: conn.rollback()
            # This is the error you were seeing. Now it should be fixed.
            print(f"DATABASE ERROR during volunteer application: {e}")
            flash("An error occurred while processing your application. Please try again.", "danger")
        finally:
            if conn and conn.is_connected():
                cursor.close()
                conn.close()

    return render_template("volunteer/volunteer_application.html")


# @volunteer_bp.route("/dashboard")
# def volunteer_dashboard():
#     """
#     Renders the main dashboard for a logged-in volunteer.
#     """
#     # if 'user_id' not in session or session.get('role') != 'volunteer':
#     #     flash("You must be logged in as a volunteer to see the dashboard.", "warning")
#     #     return redirect(url_for('auth.login'))
    
#     # You can add queries here to fetch dashboard stats if needed
#     return render_template("volunteer/dashboard.html")
# In blueprints/volunteer.py

@volunteer_bp.route("/dashboard")
def volunteer_dashboard():
    """
    CORRECTED: This function now fetches the logged-in volunteer's data
    and passes it to the dashboard template.
    """
    # 1. Security Check: Make sure the user is logged in and is a volunteer.
    # if 'user_id' not in session or session.get('role') != 'volunteer':
    #     flash("You must be logged in as a volunteer to see the dashboard.", "warning")
    #     return redirect(url_for('auth.login'))

    conn = None
    try:
        # 2. Fetch the user's data from the database using their session ID.
        volunteer_user_id = session["user_id"]
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        # The template needs `first_name`, which is in the `users` table.
        cursor.execute("SELECT * FROM users WHERE id = %s", (volunteer_user_id,))
        volunteer_user = cursor.fetchone()

        if not volunteer_user:
            flash("Could not find your volunteer profile.", "danger")
            return redirect(url_for('auth.logout'))
        
        # 3. THIS IS THE FIX: Pass the fetched data to the template.
        return render_template("volunteer/dashboard.html", volunteer=volunteer_user)

    except Exception as e:
        print(f"DATABASE ERROR in volunteer_dashboard: {e}")
        flash("An error occurred while loading your dashboard.", "danger")
        return redirect(url_for('main.user_dahsboard'))
    finally:
        if conn and conn.is_connected():
            if 'cursor' in locals() and cursor:
                cursor.close()
            conn.close()

@volunteer_bp.route("/available-events")
def available_events():
    """
    Fetches all upcoming events and their available tasks to display on the page.
    """
    # if 'user_id' not in session or session.get('role') != 'volunteer':
    #     flash("Please log in to view available events.", "warning")
    #     return redirect(url_for('auth.login'))

    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        # Step 1: Get all upcoming events.
        cursor.execute("""
            SELECT event_id, title, event_date, 
                   TIME_FORMAT(event_time, '%%h:%%i %%p') as event_time, 
                   location, volunteers_needed
            FROM events 
            WHERE status = 'upcoming' AND event_date >= CURDATE()
            ORDER BY event_date ASC
        """)
        events = cursor.fetchall()

        if not events:
            return render_template("volunteer/available_events.html", available_events=[])

        # Step 2: Get all tasks for these events in a single, efficient query.
        event_ids = [event['event_id'] for event in events]
        placeholders = ', '.join(['%s'] * len(event_ids))
        
        tasks_query = f"""
            SELECT task_id, task_description, event_id, volunteer_id 
            FROM volunteer_tasks 
            WHERE event_id IN ({placeholders})
        """
        cursor.execute(tasks_query, tuple(event_ids))
        all_tasks = cursor.fetchall()

        # Step 3: Process the tasks data in Python to attach to events.
        available_tasks_by_event = {}
        slots_taken_by_event = {}
        for task in all_tasks:
            event_id = task['event_id']
            if event_id not in available_tasks_by_event:
                available_tasks_by_event[event_id] = []
                slots_taken_by_event[event_id] = 0

            # If volunteer_id is NULL, the task is available
            if task['volunteer_id'] is None:
                available_tasks_by_event[event_id].append(task)
            else: # Otherwise, a slot is taken
                slots_taken_by_event[event_id] += 1
        
        # Step 4: Loop through events and attach the processed data.
        for event in events:
            event_id = event['event_id']
            event['available_tasks'] = available_tasks_by_event.get(event_id, [])
            taken_slots = slots_taken_by_event.get(event_id, 0)
            event['slots_available'] = event['volunteers_needed'] - taken_slots

        return render_template("volunteer/available_events.html", available_events=events)

    except Error as e:
        print(f"DATABASE ERROR in available_events: {e}")
        return render_template("volunteer/available_events.html", available_events=[])
    
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

# @volunteer_bp.route('/my_tasks')
# def my_tasks():
#     """
#     This route handles BOTH the initial page load and subsequent AJAX filter requests
#     for the "My Tasks" page.
#     """
#     # if 'user_id' not in session or session.get('role') != 'volunteer':
#     #     flash("Please log in to see your tasks.", "warning")
#     #     return redirect(url_for('auth.login'))

#     conn = None
#     try:
#         conn = get_db_connection()
#         cursor = conn.cursor(dictionary=True)
#         volunteer_user_id = session['user_id']

#         query = """
#             SELECT
#                 vt.task_id AS id, e.title, vt.task_description AS description,
#                 DATE_FORMAT(e.event_date, '%%Y-%%m-%%d') AS date,
#                 DATE_FORMAT(e.event_time, '%%h:%%i %%p') AS time,
#                 e.location, vt.status
#             FROM volunteer_tasks AS vt
#             JOIN events AS e ON vt.event_id = e.event_id
#             WHERE vt.volunteer_id = %s
#             ORDER BY e.event_date ASC;
#         """
#         cursor.execute(query, (volunteer_user_id,))
#         tasks = cursor.fetchall()

#         # If the request came from JavaScript (AJAX), return just the data.
#         if request.args.get('ajax') == '1':
#             return jsonify(tasks)
        
#         # Otherwise, render the full HTML page.
#         return render_template("volunteer/my_tasks.html", tasks=tasks)

#     except Error as e:
#         print(f"Database error in my_tasks: {e}")
#         if request.args.get('ajax') == '1':
#             return jsonify({"error": "Could not fetch tasks"}), 500
#         else:
#             return "Error loading tasks.", 500
#     finally:
#         if conn and conn.is_connected():
#             cursor.close()
#             conn.close()
# @volunteer_bp.route('/my_tasks')
# def my_tasks():
#     """
#     This route correctly fetches all tasks assigned to the logged-in volunteer
#     and serves them to the my_tasks.html template.
#     """
#     # CRITICAL: Uncomment this security check to protect your page.
#     # if 'user_id' not in session or session.get('role') != 'volunteer':
#     #     flash("Please log in to see your tasks.", "warning")
#     #     return redirect(url_for('auth.login'))

#     conn = None
#     try:
#         conn = get_db_connection()
#         cursor = conn.cursor(dictionary=True)
#         volunteer_user_id = session['user_id']

#         # This query correctly fetches tasks for ONLY the logged-in volunteer.
#         query = """
#             SELECT
#                 vt.task_id AS id,
#                 e.title,
#                 vt.task_description AS description,
#                 DATE_FORMAT(e.event_date, '%%Y-%%m-%%d') AS date,
#                 DATE_FORMAT(e.event_time, '%%h:%%i %%p') AS time,
#                 e.location,
#                 vt.status
#             FROM volunteer_tasks AS vt
#             JOIN events AS e ON vt.event_id = e.event_id
#             WHERE vt.volunteer_id = %s
#             ORDER BY e.event_date ASC;
#         """
#         cursor.execute(query, (volunteer_user_id,))
#         tasks = cursor.fetchall()

#         # Handle requests from the page's JavaScript filter
#         if request.args.get('ajax') == '1':
#             return jsonify(tasks)
        
#         # Handle the initial page load
#         return render_template("volunteer/my_tasks.html", tasks=tasks)

#     except Error as e:
#         print(f"Database error in my_tasks: {e}")
#         if request.args.get('ajax') == '1':
#             return jsonify({"error": "Could not fetch tasks"}), 500
#         else:
#             return "Error loading tasks.", 500
#     finally:
#         if conn and conn.is_connected():
#             cursor.close()
#             conn.close()
# @volunteer_bp.route('/my_tasks')
# def my_tasks():
#     """
#     CORRECTED: The DATE_FORMAT in the SQL query is now fixed.
#     """
#     # if 'user_id' not in session or session.get('role') != 'volunteer':
#     #     flash("Please log in to see your tasks.", "warning")
#     #     return redirect(url_for('auth.login'))

#     conn = None
#     try:
#         conn = get_db_connection()
#         cursor = conn.cursor(dictionary=True)
#         volunteer_user_id = session['user_id']

#         # --- THE FIX IS IN THESE TWO LINES ---
#         query = """
#             SELECT
#                 vt.task_id AS id, e.title, vt.task_description AS description,
#                 DATE_FORMAT(e.event_date, '%Y-%m-%d') AS date,
#                 DATE_FORMAT(e.event_time, '%h:%i %p') AS time,
#                 e.location, vt.status
#             FROM volunteer_tasks AS vt
#             JOIN events AS e ON vt.event_id = e.event_id
#             WHERE vt.volunteer_id = %s
#             ORDER BY e.event_date ASC;
#         """
#         # --- END OF FIX ---

#         cursor.execute(query, (volunteer_user_id,))
#         tasks = cursor.fetchall()

#         if request.args.get('ajax') == '1':
#             return jsonify(tasks)
        
#         return render_template("volunteer/my_tasks.html", tasks=tasks)

#     except Error as e:
#         print(f"Database error in my_tasks: {e}")
#         if request.args.get('ajax') == '1':
#             return jsonify({"error": "Could not fetch tasks"}), 500
#         else:
#             return "Error loading tasks.", 500
#     finally:
#         if conn and conn.is_connected():
#             cursor.close()
#             conn.close()
# In blueprints/volunteer.py

@volunteer_bp.route('/my_tasks')
def my_tasks():
    """
    CORRECTED: The 'All' filter now correctly shows only active ('assigned') tasks,
    and excludes 'completed' tasks.
    """
    # if 'user_id' not in session or session.get('role') != 'volunteer':
    #     flash("Please log in to see your tasks.", "warning")
    #     return redirect(url_for('auth.login'))

    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        volunteer_user_id = session['user_id']

        # Get the filter from the URL (e.g., ?filter=completed).
        current_filter = request.args.get('filter', 'all')

        # Start with the base query
        query = """
            SELECT
                vt.task_id AS id, e.title, vt.task_description AS description,
                DATE_FORMAT(e.event_date, '%Y-%m-%d') AS date,
                DATE_FORMAT(e.event_time, '%h:%i %p') AS time,
                e.location, vt.status
            FROM volunteer_tasks AS vt
            JOIN events AS e ON vt.event_id = e.event_id
            WHERE vt.volunteer_id = %s
        """
        params = [volunteer_user_id]

        # --- THIS IS THE CORRECTED LOGIC ---
        # If the filter is 'completed', show only completed tasks.
        if current_filter == 'completed':
            query += " AND vt.status = %s"
            params.append('completed')
        # Otherwise (for 'all', 'upcoming', etc.), show only ACTIVE tasks.
        else:
            query += " AND vt.status = %s"
            params.append('assigned')
        # --- END OF FIX ---

        query += " ORDER BY e.event_date ASC;"
        
        cursor.execute(query, tuple(params))
        tasks = cursor.fetchall()

        if request.args.get('ajax') == '1':
            return jsonify(tasks)
        
        return render_template("volunteer/my_tasks.html", tasks=tasks)

    except Error as e:
        print(f"Database error in my_tasks: {e}")
        if request.args.get('ajax') == '1':
            return jsonify({"error": "Could not fetch tasks"}), 500
        else:
            return "Error loading tasks.", 500
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

@volunteer_bp.route("/event-history")
def event_history_page():
    """
    Renders the main HTML page for the event history view.
    The data is loaded separately by an API call from the page's JavaScript.
    """
    # if 'user_id' not in session or session.get('role') != 'volunteer':
    #     return redirect(url_for('auth.login'))
    return render_template("volunteer/event_history.html")

# =============================================================================
# API ROUTES (These are called by JavaScript and return JSON data)
# =============================================================================

@volunteer_bp.route("/register-for-event", methods=["POST"])
def register_for_event():
    """
    Handles a volunteer's registration for a specific task.
    """
    if 'user_id' not in session or session.get('role') != 'volunteer':
        return jsonify({"success": False, "message": "Authorization failed."}), 401

    volunteer_user_id = session["user_id"] # Use user_id for the volunteer_tasks table
    data = request.get_json()
    event_id = data.get("eventId")
    task_id = data.get("taskId")

    if not event_id or not task_id:
        return jsonify({"success": False, "message": "Missing event or task ID."}), 400

    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Atomically update the task. This prevents two people from getting the same task.
        # It will only update if the volunteer_id is currently NULL.
        update_query = """
            UPDATE volunteer_tasks 
            SET volunteer_id = %s, status = 'assigned'
            WHERE task_id = %s AND event_id = %s AND volunteer_id IS NULL
        """
        cursor.execute(update_query, (volunteer_user_id, task_id, event_id))
        
        # If no rows were changed, it means someone else just took the task.
        if cursor.rowcount == 0:
            conn.rollback()
            return jsonify({"success": False, "message": "This task was just taken by another volunteer. Please refresh and try another."}), 409
        
        conn.commit()
        return jsonify({"success": True, "message": "Successfully registered for the task!"})

    except Error as e:
        if conn: conn.rollback()
        print(f"Database error in register_for_event: {e}")
        return jsonify({"success": False, "message": "A database error occurred."}), 500
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()


@volunteer_bp.route('/tasks/<int:task_id>/status', methods=['PUT'])
def update_task_status(task_id):
    """
    Handles marking a task as 'completed' and updates the total hours.
    """
   
    volunteer_user_id = session.get("user_id")
    # We also need volunteer_id for the volunteers table, if you stored it in the session
    volunteer_id = session.get("volunteer_id") 

    data = request.get_json()
    new_status = data.get('status')
    hours_worked = data.get('hours_worked')

    if new_status != 'completed' or not hours_worked:
        return jsonify(success=False, message="Invalid status or missing hours"), 400

    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Step 1: Update the task in volunteer_tasks, ensuring it belongs to this user.
        update_task_query = """
            UPDATE volunteer_tasks 
            SET status = %s, hours_contributed = %s
            WHERE task_id = %s AND volunteer_id = %s
        """
        cursor.execute(update_task_query, (new_status, hours_worked, task_id, volunteer_user_id))
        
        if cursor.rowcount > 0:
            # Step 2: If the first update worked, add hours to the main volunteers table.
            # This requires volunteer_id to be in the session when they log in.
            if volunteer_id:
                update_volunteer_hours_query = """
                    UPDATE volunteers 
                    SET hours_contributed = hours_contributed + %s 
                    WHERE volunteer_id = %s
                """
                cursor.execute(update_volunteer_hours_query, (hours_worked, volunteer_id))
            
            conn.commit()
            return jsonify(success=True, message="Task marked as complete!")
        else:
            conn.rollback()
            return jsonify(success=False, message="Task not found or you do not have permission to update it."), 404

    except Error as err:
        if conn: conn.rollback()
        return jsonify(success=False, message=f"Database error: {err}"), 500
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

# @volunteer_bp.route("/api/event-history")
# def api_event_history():
#     """
#     API endpoint to fetch a volunteer's completed event history.
#     """
#     if 'user_id' not in session:
#         return jsonify([])

#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)
#     query = """
#         SELECT e.event_id, e.title, e.event_date AS date,
#                SUM(vt.hours_contributed) AS hours,
#                GROUP_CONCAT(vt.task_description SEPARATOR ', ') AS role
#         FROM volunteer_tasks AS vt 
#         JOIN events AS e ON vt.event_id = e.event_id
#         WHERE vt.volunteer_id = %s AND vt.status = 'completed'
#         GROUP BY e.event_id
#         ORDER BY e.event_date DESC
#     """
#     cursor.execute(query, (session["user_id"],))
#     history = cursor.fetchall()
#     cursor.close()
#     conn.close()

#     # Convert date objects to strings for JSON
#     for event in history:
#         if isinstance(event.get('date'), date):
#             event['date'] = event['date'].strftime('%Y-%m-%d')
#     return jsonify(history)
# # In blueprints/volunteer.py

# # ... (add this function after your api_event_history function) ...

# @volunteer_bp.route("/api/certificate/<int:event_id>")
# def api_get_certificate_data(event_id):
#     """
#     API endpoint to fetch the specific data needed to generate a certificate
#     for a given event and the logged-in volunteer.
#     """
#     if 'user_id' not in session or session.get('role') != 'volunteer':
#         return jsonify(error="Not authorized"), 401

#     conn = None
#     try:
#         conn = get_db_connection()
#         cursor = conn.cursor(dictionary=True)
#         volunteer_user_id = session['user_id']
        
#         # This query gets the user's name, the event title, date, and sums up the hours
#         # for that specific event and volunteer.
#         query = """
#             SELECT 
#                 u.username AS userName, 
#                 e.title AS eventTitle, 
#                 e.event_date AS eventDate,
#                 SUM(vt.hours_contributed) AS hours
#             FROM volunteer_tasks AS vt 
#             JOIN events AS e ON vt.event_id = e.event_id
#             JOIN users AS u ON vt.volunteer_id = u.id
#             WHERE vt.volunteer_id = %s 
#               AND vt.event_id = %s 
#               AND vt.status = 'completed'
#             GROUP BY u.username, e.title, e.event_date
#         """
#         cursor.execute(query, (volunteer_user_id, event_id))
#         cert_data = cursor.fetchone()

#         if not cert_data:
#             return jsonify(error="Certificate data not found for this event"), 404

#         # Convert the date to a nicely formatted string for the certificate
#         if isinstance(cert_data.get('eventDate'), date):
#             cert_data['eventDate'] = cert_data['eventDate'].strftime('%B %d, %Y')
            
#         return jsonify(cert_data)

#     except Error as e:
#         print(f"DATABASE ERROR in get_certificate_data: {e}")
#         return jsonify(error="Database query failed"), 500
#     finally:
#         if conn and conn.is_connected():
#             cursor.close()
#             conn.close()
@volunteer_bp.route("/api/event-history")
def api_event_history():
    """
    API endpoint to fetch a volunteer's completed event history.
    """
    if 'user_id' not in session:
        return jsonify([])

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT e.event_id, e.title, e.event_date AS date,
               SUM(vt.hours_contributed) AS hours,
               GROUP_CONCAT(vt.task_description SEPARATOR ', ') AS role
        FROM volunteer_tasks AS vt 
        JOIN events AS e ON vt.event_id = e.event_id
        WHERE vt.volunteer_id = %s AND vt.status = 'completed'
        GROUP BY e.event_id, e.title, e.event_date
        ORDER BY e.event_date DESC
    """
    cursor.execute(query, (session["user_id"],))
    history = cursor.fetchall()
    cursor.close()
    conn.close()

    for event in history:
        if isinstance(event.get('date'), date):
            event['date'] = event['date'].strftime('%Y-%m-%d')
    return jsonify(history)


# --- ADD DEBUGGING TO THIS FUNCTION ---
@volunteer_bp.route("/api/certificate/<int:event_id>")
def api_get_certificate_data(event_id):
    """
    API endpoint to fetch certificate data. NOW WITH DEBUGGING.
    """
    print(f"\n--- DEBUG: Certificate API called for event_id: {event_id} ---")
    
    # if 'user_id' not in session or session.get('role') != 'volunteer':
    #     print("DEBUG: Authorization failed. User not logged in or wrong role.")
    #     return jsonify(error="Not authorized"), 401

    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        volunteer_user_id = session['user_id']
        print(f"DEBUG: Fetching data for user_id: {volunteer_user_id}")
        
        query = """
            SELECT u.username AS userName, e.title AS eventTitle, e.event_date AS eventDate,
                   SUM(vt.hours_contributed) AS hours
            FROM volunteer_tasks AS vt 
            JOIN events AS e ON vt.event_id = e.event_id
            JOIN users AS u ON vt.volunteer_id = u.id
            WHERE vt.volunteer_id = %s AND vt.event_id = %s AND vt.status = 'completed'
            GROUP BY u.username, e.title, e.event_date
        """
        cursor.execute(query, (volunteer_user_id, event_id))
        cert_data = cursor.fetchone()
        
        print(f"DEBUG: SQL query result: {cert_data}")

        if not cert_data:
            print("DEBUG: No certificate data found in database.")
            return jsonify(error="Certificate data not found for this event"), 404

        if isinstance(cert_data.get('eventDate'), date):
            cert_data['eventDate'] = cert_data['eventDate'].strftime('%B %d, %Y')
            
        print("DEBUG: Successfully found and formatted data. Returning JSON.")
        return jsonify(cert_data)

    except Error as e:
        print(f"!!! DATABASE ERROR in get_certificate_data: {e}")
        return jsonify(error="Database query failed"), 500
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()
        print("--- DEBUG: Certificate API finished ---")
# @volunteer_bp.route("/api/dashboard/data")
# def api_dashboard_data():
#     """Provides the main statistics and chart data for the volunteer dashboard."""
#     if not is_volunteer():
#         return jsonify(error="Unauthorized"), 401
    
#     conn = None
#     try:
#         conn = get_db_connection()
#         cursor = conn.cursor(dictionary=True)
#         volunteer_user_id = session['user_id']

#         # --- Fetch Stats ---
#         cursor.execute("SELECT COUNT(*) AS count FROM volunteer_tasks WHERE volunteer_id = %s AND status = 'assigned'", (volunteer_user_id,))
#         upcoming_tasks = cursor.fetchone()['count']

#         cursor.execute("SELECT COALESCE(SUM(hours_contributed), 0) AS total FROM volunteer_tasks WHERE volunteer_id = %s AND status = 'completed'", (volunteer_user_id,))
#         total_hours = cursor.fetchone()['total']

#         cursor.execute("SELECT COUNT(DISTINCT event_id) AS count FROM volunteer_tasks WHERE volunteer_id = %s AND status = 'completed'", (volunteer_user_id,))
#         events_completed = cursor.fetchone()['count']

#         # --- Fetch Chart Data ---
#         cursor.execute("""
#             SELECT MONTHNAME(e.event_date) as month, SUM(vt.hours_contributed) as total_hours
#             FROM volunteer_tasks vt JOIN events e ON vt.event_id = e.event_id
#             WHERE vt.volunteer_id = %s AND vt.status = 'completed' AND e.event_date >= DATE_SUB(CURDATE(), INTERVAL 6 MONTH)
#             GROUP BY YEAR(e.event_date), MONTH(e.event_date) ORDER BY YEAR(e.event_date) ASC, MONTH(e.event_date) ASC
#         """, (volunteer_user_id,))
#         hours_by_month_data = cursor.fetchall()

#         # --- Prepare JSON Response ---
#         response_data = {
#             "stats": {
#                 "upcomingTasks": upcoming_tasks,
#                 "hoursContributed": total_hours,
#                 "eventsCompleted": events_completed,
#                 "achievements": 0  # Placeholder
#             },
#             "charts": {
#                 "hoursByMonth": {
#                     "labels": [item['month'] for item in hours_by_month_data],
#                     "data": [item['total_hours'] for item in hours_by_month_data]
#                 },
#                 "completionRate": {"labels": [], "data": []},
#                 "eventCategories": {"labels": [], "data": []}
#             }
#         }
#         return jsonify(response_data)

#     except Error as e:
#         print(f"DATABASE ERROR in dashboard_data: {e}")
#         return jsonify(error="Database query failed"), 500
#     finally:
#         if conn and conn.is_connected(): conn.close()


# @volunteer_bp.route("/api/dashboard/upcoming")
# def api_dashboard_upcoming_tasks():
#     """Provides a list of the next few upcoming tasks."""
#     if not is_volunteer():
#         return jsonify(error="Unauthorized"), 401
    
#     conn = None
#     try:
#         conn = get_db_connection()
#         cursor = conn.cursor(dictionary=True)
#         query = """
#             SELECT e.title AS event_name, vt.task_description AS task_name,
#                    DATE_FORMAT(e.event_date, '%Y-%m-%d') AS event_date
#             FROM volunteer_tasks vt JOIN events e ON vt.event_id = e.event_id
#             WHERE vt.volunteer_id = %s AND vt.status = 'assigned'
#             ORDER BY e.event_date ASC LIMIT 5 
#         """
#         cursor.execute(query, (session['user_id'],))
#         return jsonify(cursor.fetchall())
#     except Error as e:
#         print(f"DATABASE ERROR in dashboard_upcoming: {e}")
#         return jsonify(error="Database query failed"), 500
#     finally:
#         if conn and conn.is_connected(): conn.close()


# @volunteer_bp.route("/api/dashboard/recent")
# def api_dashboard_recent_history():
#     """Provides a list of the most recently completed events."""
#     if not is_volunteer():
#         return jsonify(error="Unauthorized"), 401
    
#     conn = None
#     try:
#         conn = get_db_connection()
#         cursor = conn.cursor(dictionary=True)
#         query = """
#             SELECT e.title AS event_name, DATE_FORMAT(e.event_date, '%Y-%m-%d') AS event_date,
#                    SUM(vt.hours_contributed) AS hours_contributed, 'Completed' AS status
#             FROM volunteer_tasks vt JOIN events e ON vt.event_id = e.event_id
#             WHERE vt.volunteer_id = %s AND vt.status = 'completed'
#             GROUP BY e.event_id, e.title, e.event_date
#             ORDER BY e.event_date DESC LIMIT 5
#         """
#         cursor.execute(query, (session['user_id'],))
#         return jsonify(cursor.fetchall())
#     except Error as e:
#         print(f"DATABASE ERROR in dashboard_recent: {e}")
#         return jsonify(error="Database query failed"), 500
#     finally:
#         if conn and conn.is_connected(): conn.close()
# @volunteer_bp.route("/api/dashboard/data")
# def api_dashboard_data():
#     """Provides the main statistics and chart data for the volunteer dashboard."""
#     if not is_volunteer():
#         return jsonify(error="Unauthorized"), 401
    
#     conn = get_db_connection()
#     if not conn:
#         return jsonify(error="Database connection failed"), 500

#     try:
#         cursor = conn.cursor(dictionary=True)
#         volunteer_user_id = session['user_id']

#         # --- Fetch Stats ---
#         cursor.execute("SELECT COUNT(*) AS count FROM volunteer_tasks WHERE volunteer_id = %s AND status = 'assigned'", (volunteer_user_id,))
#         upcoming_tasks = cursor.fetchone()['count']

#         cursor.execute("SELECT COALESCE(SUM(hours_contributed), 0) AS total FROM volunteer_tasks WHERE volunteer_id = %s AND status = 'completed'", (volunteer_user_id,))
#         total_hours = cursor.fetchone()['total']

#         cursor.execute("SELECT COUNT(DISTINCT event_id) AS count FROM volunteer_tasks WHERE volunteer_id = %s AND status = 'completed'", (volunteer_user_id,))
#         events_completed = cursor.fetchone()['count']
# @volunteer_bp.route("/api/dashboard/data")
# def api_dashboard_data():
#     """Provides the main statistics and chart data for the volunteer dashboard."""
#     if not is_volunteer():
#         return jsonify(error="Unauthorized"), 401
    
#     conn = get_db_connection()
#     if not conn:
#         return jsonify(error="Database connection failed"), 500

#     try:
#         cursor = conn.cursor(dictionary=True)
#         # CHANGE THIS LINE: Use volunteer_id instead of user_id
#         volunteer_user_id = session['volunteer_id']

#         # --- Fetch Stats ---
#         cursor.execute("SELECT COUNT(*) AS count FROM volunteer_tasks WHERE volunteer_id = %s AND status = 'assigned'", (volunteer_user_id,))
#         upcoming_tasks = cursor.fetchone()['count']

#         # ... rest of your code remains the same

#         # --- Fetch Chart Data ---
#         chart_query = """
#             SELECT MONTHNAME(e.event_date) as month, SUM(vt.hours_contributed) as total_hours
#             FROM volunteer_tasks vt JOIN events e ON vt.event_id = e.event_id
#             WHERE vt.volunteer_id = %s AND vt.status = 'completed' AND e.event_date >= DATE_SUB(CURDATE(), INTERVAL 6 MONTH)
#             GROUP BY YEAR(e.event_date), MONTH(e.event_date), month ORDER BY YEAR(e.event_date) ASC, MONTH(e.event_date) ASC
#         """
#         cursor.execute(chart_query, (volunteer_user_id,))
#         hours_by_month_data = cursor.fetchall()

#         # --- Prepare JSON Response ---
#         response_data = {
#             "stats": { "upcomingTasks": upcoming_tasks, "hoursContributed": float(total_hours), "eventsCompleted": events_completed, "achievements": 0 },
#             "charts": {
#                 "hoursByMonth": { "labels": [item['month'] for item in hours_by_month_data], "data": [float(item['total_hours']) for item in hours_by_month_data] },
#                 "completionRate": {"labels": [], "data": []},
#                 "eventCategories": {"labels": [], "data": []}
#             }
#         }
#         return jsonify(response_data)

#     except Error as e:
#         print(f"DATABASE ERROR in api_dashboard_data: {e}")
#         return jsonify(error="Database query failed"), 500
#     finally:
#         if conn and conn.is_connected():
#             conn.close()
# In EVENT/blueprints/volunteer.py

# Your other imports (Blueprint, jsonify, session, etc.) and is_volunteer() function go here...
# from mysql.connector import Error

@volunteer_bp.route("/api/dashboard/data")
def api_dashboard_data():
    """Provides the main statistics and chart data for the volunteer dashboard."""
    if not is_volunteer():
        return jsonify(error="Unauthorized"), 401
    
    volunteer_id = session['volunteer_id']
    
    conn = get_db_connection()
    if not conn:
        return jsonify(error="Database connection failed"), 500

    try:
        cursor = conn.cursor(dictionary=True)

        # --- Step 1: Fetch Main Stats ---
        cursor.execute("SELECT COUNT(*) AS count FROM volunteer_tasks WHERE volunteer_id = %s AND status = 'assigned'", (volunteer_id,))
        upcoming_tasks = cursor.fetchone()['count']

        cursor.execute("SELECT COALESCE(SUM(hours_contributed), 0) AS total FROM volunteer_tasks WHERE volunteer_id = %s AND status = 'completed'", (volunteer_id,))
        total_hours = cursor.fetchone()['total']

        cursor.execute("SELECT COUNT(DISTINCT event_id) AS count FROM volunteer_tasks WHERE volunteer_id = %s AND status = 'completed'", (volunteer_id,))
        events_completed = cursor.fetchone()['count']

        # --- Step 2: Fetch Data for All Charts ---

        # Chart 1: Hours by Month
        cursor.execute("""
            SELECT MONTHNAME(e.event_date) as month, SUM(vt.hours_contributed) as total_hours
            FROM volunteer_tasks vt JOIN events e ON vt.event_id = e.event_id
            WHERE vt.volunteer_id = %s AND vt.status = 'completed' AND e.event_date >= DATE_SUB(CURDATE(), INTERVAL 6 MONTH)
            GROUP BY YEAR(e.event_date), MONTH(e.event_date), month ORDER BY YEAR(e.event_date) ASC, MONTH(e.event_date) ASC
        """, (volunteer_id,))
        hours_by_month_data = cursor.fetchall()

        # Chart 2: Task Completion Rate (NEW QUERY)
        cursor.execute("""
            SELECT status, COUNT(*) as count 
            FROM volunteer_tasks 
            WHERE volunteer_id = %s AND status IN ('assigned', 'completed')
            GROUP BY status
        """, (volunteer_id,))
        completion_data = cursor.fetchall()
        # Process data for the chart
        completion_dict = {row['status']: row['count'] for row in completion_data}
        completion_chart_data = {
            'labels': ['Completed', 'Pending'],
            'data': [
                completion_dict.get('completed', 0),
                completion_dict.get('assigned', 0)  # 'assigned' tasks are pending
            ]
        }

        # Chart 3: Event Categories (NEW QUERY)
        cursor.execute("""
            SELECT e.category, COUNT(DISTINCT e.event_id) as count
            FROM volunteer_tasks vt JOIN events e ON vt.event_id = e.event_id
            WHERE vt.volunteer_id = %s
            GROUP BY e.category
            ORDER BY count DESC
        """, (volunteer_id,))
        categories_data = cursor.fetchall()

        # --- Step 3: Prepare JSON Response ---
        response_data = {
            "stats": { 
                "upcomingTasks": upcoming_tasks, 
                "hoursContributed": float(total_hours), 
                "eventsCompleted": events_completed, 
                "achievements": 0 
            },
            "charts": {
                "hoursByMonth": { 
                    "labels": [item['month'] for item in hours_by_month_data], 
                    "data": [float(item['total_hours']) for item in hours_by_month_data] 
                },
                "completionRate": completion_chart_data,
                "eventCategories": {
                    "labels": [item['category'] for item in categories_data if item['category']], # Avoid None categories
                    "data": [item['count'] for item in categories_data if item['category']]
                }
            }
        }
        return jsonify(response_data)

    except Error as e:
        print(f"DATABASE ERROR in api_dashboard_data: {e}")
        return jsonify(error="Database query failed"), 500
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

# --- API Endpoint for Upcoming Tasks List ---
# @volunteer_bp.route("/api/dashboard/upcoming")
# def api_dashboard_upcoming_tasks():
#     """Provides a list of the next 5 upcoming tasks."""
#     if not is_volunteer():
#         return jsonify(error="Unauthorized"), 401
    
#     conn = get_db_connection()
#     if not conn:
#         return jsonify(error="Database connection failed"), 500
        
#     try:
#         cursor = conn.cursor(dictionary=True)
#         query = """
#             SELECT e.title AS event_name, vt.task_description AS task_name,
#                    DATE_FORMAT(e.event_date, '%d %b %Y') AS event_date
#             FROM volunteer_tasks vt JOIN events e ON vt.event_id = e.event_id
#             WHERE vt.volunteer_id = %s AND vt.status = 'assigned'
#             ORDER BY e.event_date ASC LIMIT 5 
#         """
#         cursor.execute(query, (session['user_id'],))
#         tasks = cursor.fetchall()
#         return jsonify(tasks)
        
#     except Error as e:
#         print(f"DATABASE ERROR in api_dashboard_upcoming_tasks: {e}")
#         return jsonify(error="Database query failed"), 500
#     finally:
#         if conn and conn.is_connected():
#             conn.close()
@volunteer_bp.route("/api/dashboard/upcoming")
def api_dashboard_upcoming_tasks():
    if not is_volunteer():
        return jsonify(error="Unauthorized"), 401
    
    conn = get_db_connection()
    if not conn:
        return jsonify(error="Database connection failed"), 500
        
    try:
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT e.title AS event_name, vt.task_description AS task_name,
                   DATE_FORMAT(e.event_date, '%d %b %Y') AS event_date
            FROM volunteer_tasks vt JOIN events e ON vt.event_id = e.event_id
            WHERE vt.volunteer_id = %s AND vt.status = 'assigned'  # Use volunteer_id
            ORDER BY e.event_date ASC LIMIT 5 
        """
        # CHANGE THIS LINE: Use volunteer_id instead of user_id
        cursor.execute(query, (session['volunteer_id'],))
        tasks = cursor.fetchall()
        return jsonify(tasks)
        
    except Error as e:
        print(f"DATABASE ERROR in api_dashboard_upcoming_tasks: {e}")
        return jsonify(error="Database query failed"), 500
    finally:
        if conn and conn.is_connected():
            conn.close()


# --- API Endpoint for Recent Event History Table ---
# @volunteer_bp.route("/api/dashboard/recent")
# def api_dashboard_recent_history():
#     """Provides a list of the 5 most recently completed events."""
#     if not is_volunteer():
#         return jsonify(error="Unauthorized"), 401
    
#     conn = get_db_connection()
#     if not conn:
#         return jsonify(error="Database connection failed"), 500
        
#     try:
#         cursor = conn.cursor(dictionary=True)
#         query = """
#             SELECT 
#                 e.title AS event_name, 
#                 DATE_FORMAT(e.event_date, '%d %b %Y') AS event_date,
#                 SUM(vt.hours_contributed) AS hours_contributed, 
#                 'Completed' AS status
#             FROM volunteer_tasks vt JOIN events e ON vt.event_id = e.event_id
#             WHERE vt.volunteer_id = %s AND vt.status = 'completed'
#             GROUP BY e.event_id, e.title, e.event_date
#             ORDER BY e.event_date DESC LIMIT 5
#         """
#         cursor.execute(query, (session['user_id'],))
#         events = cursor.fetchall()
#         for event in events:
#             if event['hours_contributed'] is not None:
#                 event['hours_contributed'] = float(event['hours_contributed'])
#         return jsonify(events)
# @volunteer_bp.route("/api/dashboard/recent")
# def api_dashboard_recent_history():
#     if not is_volunteer():
#         return jsonify(error="Unauthorized"), 401
    
#     conn = get_db_connection()
#     if not conn:
#         return jsonify(error="Database connection failed"), 500
        
#     try:
#         cursor = conn.cursor(dictionary=True)
#         query = """
#             SELECT 
#                 e.title AS event_name, 
#                 DATE_FORMAT(e.event_date, '%d %b %Y') AS event_date,
#                 SUM(vt.hours_contributed) AS hours_contributed, 
#                 'Completed' AS status
#             FROM volunteer_tasks vt JOIN events e ON vt.event_id = e.event_id
#             WHERE vt.volunteer_id = %s AND vt.status = 'completed'  # Use volunteer_id
#             GROUP BY e.event_id, e.title, e.event_date
#             ORDER BY e.event_date DESC LIMIT 5
#         """
#         # CHANGE THIS LINE: Use volunteer_id instead of user_id
#         cursor.execute(query, (session['volunteer_id'],))
#         events = cursor.fetchall()
#         for event in events:
#             if event['hours_contributed'] is not None:
#                 event['hours_contributed'] = float(event['hours_contributed'])
#         return jsonify(events)
#     # ... rest of your code

#     except Error as e:
#         print(f"DATABASE ERROR in api_dashboard_recent_history: {e}")
#         return jsonify(error="Database query failed"), 500
#     finally:
#         if conn and conn.is_connected():
#             conn.close()        
# In EVENT/blueprints/volunteer.py

@volunteer_bp.route("/api/dashboard/recent")
def api_dashboard_recent_history():
    """Provides a list of the 5 most recently completed events for the dashboard."""
    if not is_volunteer():
        return jsonify(error="Unauthorized"), 401
    
    volunteer_id = session['volunteer_id']
    conn = get_db_connection()
    if not conn:
        return jsonify(error="Database connection failed"), 500
        
    try:
        cursor = conn.cursor(dictionary=True)
        # THE FIX IS HERE: All '%' in DATE_FORMAT are now '%%'
        query = """
            SELECT 
                e.title AS event_name, 
                DATE_FORMAT(e.event_date, '%%d %%b %%Y') AS event_date,
                SUM(vt.hours_contributed) AS hours_contributed, 
                'Completed' AS status
            FROM volunteer_tasks vt JOIN events e ON vt.event_id = e.event_id
            WHERE vt.volunteer_id = %s AND vt.status = 'completed'
            GROUP BY e.event_id, e.title, e.event_date
            ORDER BY e.event_date DESC LIMIT 5
        """
        cursor.execute(query, (volunteer_id,))
        events = cursor.fetchall()

        # Convert decimal hours to float for JSON
        for event in events:
            if event.get('hours_contributed'):
                event['hours_contributed'] = float(event['hours_contributed'])
        
        return jsonify(events)

    except Error as e:
        print(f"DATABASE ERROR in api_dashboard_recent_history: {e}")
        return jsonify(error="Database query failed"), 500
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()
# def is_volunteer():
#     """Checks if the logged-in user has the 'volunteer' role in the session."""
#     # This function now exists and can be called by your routes.
#     return 'user_id' in session and session.get('role') == 'volunteer'
# def is_volunteer():
#     """Checks if the logged-in user has the 'volunteer' role in the session."""
#     print(f"DEBUG: Session keys: {list(session.keys())}")
#     print(f"DEBUG: volunteer_id in session: {'volunteer_id' in session}")
#     print(f"DEBUG: role in session: {session.get('role')}")
    
#     result = 'volunteer_id' in session and session.get('role') == 'volunteer'
#     print(f"DEBUG: is_volunteer() result: {result}")
#     return result
def is_volunteer():
    return session.get('role') == 'volunteer'
#-------------------------------------------------
# In your blueprints/volunteer.py

# @volunteer_bp.route("/become_volunteer_and_register/<int:event_id>", methods=["POST"])
# def become_volunteer_and_register(event_id):
#     if "user_id" not in session:
#         flash("Please log in to register as a volunteer.", "warning")
#         return redirect(url_for("auth.login"))

#     user_id = session["user_id"]
#     conn = None
#     try:
#         conn = get_db_connection()
#         # Use dictionary=True to access columns by name (e.g., registration['id'])
#         cursor = conn.cursor(dictionary=True)

#         # --- IMPROVEMENT: Check if already registered for this event ---
#         cursor.execute(
#             "SELECT id FROM volunteer_registrations WHERE user_id = %s AND event_id = %s",
#             (user_id, event_id)
#         )
#         existing_registration = cursor.fetchone()

#         if existing_registration:
#             flash("You are already registered as a volunteer for this event!", "info")
#             return redirect(url_for("main.event_details", event_id=event_id))

#         # --- IMPROVEMENT: Only update role if user is not already a volunteer ---
#         if session.get("role") != "volunteer":
#             cursor.execute("UPDATE users SET role = 'volunteer' WHERE id = %s", (user_id,))
#             print(f"User ID {user_id} role updated to 'volunteer'.") # Good for debugging
        
#         # Now, insert the event registration
#         cursor.execute(
#             "INSERT INTO volunteer_registrations (user_id, event_id) VALUES (%s, %s)", 
#             (user_id, event_id)
#         )
        
#         # Commit all changes (the role update AND the registration insert)
#         conn.commit()

#         # Update the session if it was changed
#         if session.get("role") != "volunteer":
#             session["role"] = "volunteer"
        
#         flash("Congratulations! You are now a volunteer and are registered for this event.", "success")

#     except Exception as e:
#         if conn:
#             conn.rollback() # Ensure rollback happens on any error
#         print(f"Error during volunteer registration: {e}")
#         flash("An error occurred during registration. Please try again.", "danger")
#         return redirect(url_for("main.event_details", event_id=event_id))
#     finally:
#         if conn and conn.is_connected():
#             cursor.close()
#             conn.close()

#     return redirect(url_for("volunteer.volunteer_dashboard"))
# from flask import flash, redirect, url_for, session
# Make sure you have other necessary imports like get_db_connection

# Assuming your blueprint is named 'volunteer_bp'
# @volunteer_bp.route(...)

@volunteer_bp.route("/become_volunteer_and_register/<int:event_id>", methods=["POST"])
def become_volunteer_and_register(event_id):
    print("\n--- [DEBUG] STARTING REGISTRATION PROCESS ---")
    
    if "user_id" not in session:
        flash("Please log in to register as a volunteer.", "warning")
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]
    conn = None
    try:
        print(f"[DEBUG] Step 1: Connecting to DB for user_id: {user_id}")
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        print("[DEBUG] Step 2: DB Connection Successful.")

        cursor.execute(
            "SELECT registration_id FROM volunteer_registrations WHERE user_id = %s AND event_id = %s",
            (user_id, event_id)
        )
        existing_registration = cursor.fetchone()
        print(f"[DEBUG] Step 3: Checked for existing registration. Found: {existing_registration}")

        if existing_registration:
            flash("You are already registered as a volunteer for this event!", "info")
            print("[DEBUG] User is already registered. Redirecting.")
            return redirect(url_for("main.event_details", event_id=event_id))

        if session.get("role") != "volunteer":
            print("[DEBUG] Step 4: User role is not 'volunteer'. Attempting to UPDATE users table.")
            cursor.execute("UPDATE users SET role = 'volunteer' WHERE id = %s", (user_id,))
            print("[DEBUG] Step 5: UPDATE users table successful.")

        print("[DEBUG] Step 6: Checking if a volunteer profile exists...")
        cursor.execute("SELECT volunteer_id FROM volunteers WHERE user_id = %s", (user_id,))
        volunteer_record = cursor.fetchone()
        print(f"[DEBUG] Step 7: Volunteer profile check complete. Found: {volunteer_record}")

        if not volunteer_record:
            print("[DEBUG] Step 8: No volunteer profile found. Creating a new one.")
            
            print("[DEBUG] Step 8a: Selecting user info from 'users' table...")
            cursor.execute("SELECT username, email FROM users WHERE id = %s", (user_id,))
            user_data = cursor.fetchone()
            print(f"[DEBUG] Step 8b: User info selected. Found: {user_data}")
            
            if user_data:
                print("[DEBUG] Step 8c: Inserting new record into 'volunteers' table...")
                cursor.execute(
                    "INSERT INTO volunteers (user_id, name, email) VALUES (%s, %s, %s)",
                    (user_id, user_data['username'], user_data['email'])
                )
                volunteer_id = cursor.lastrowid
                print(f"[DEBUG] Step 8d: New volunteer record created with volunteer_id: {volunteer_id}")
            else:
                raise Exception("CRITICAL: User data not found in users table!")
        else:
            volunteer_id = volunteer_record['volunteer_id']
            print(f"[DEBUG] Step 8: Volunteer profile already exists with volunteer_id: {volunteer_id}")

        print("[DEBUG] Step 9: Inserting into volunteer_registrations table...")
        cursor.execute(
            "INSERT INTO volunteer_registrations (user_id, event_id, status) VALUES (%s, %s, 'registered')",
            (user_id, event_id)
        )
        print("[DEBUG] Step 10: Insertion into registrations successful.")

        print("[DEBUG] Step 11: Committing transaction.")
        conn.commit()
        print("[DEBUG] Step 12: Transaction committed.")

        session["role"] = "volunteer"
        session["volunteer_id"] = volunteer_id
        flash("Congratulations! You are now a volunteer and registered for this event.", "success")

    except Exception as e:
        print(f"\n--- [DEBUG] AN ERROR OCCURRED! ---")
        print(f"[DEBUG] Error details: {e}\n")
        if conn:
            conn.rollback()
        
        flash("An unexpected error occurred during registration. Please try again.", "danger")
        return redirect(url_for("main.event_details", event_id=event_id))

    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()
        print("[DEBUG] Step 13: Database connection closed.")
        print("--- [DEBUG] ENDING REGISTRATION PROCESS ---\n")

    return redirect(url_for("volunteer.volunteer_dashboard"))