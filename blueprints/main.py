# # # # # event_management/blueprints/main.py

# # # # from flask import Blueprint, render_template

# # # # main_bp = Blueprint("main", __name__, template_folder="../../templates")

# # # # # Import the login_required decorator if you plan to use it here
# # # # # from blueprints.auth import login_required

# # # # @main_bp.route("/")
# # # # def index():
# # # #     return render_template("home.html")

# # # # @main_bp.route("/home")
# # # # def home():
# # # #     # return render_template("home.html")

# # # # @main_bp.route("/events")
# # # # # Example of using the decorator if you wanted to protect this route:
# # # # # @login_required
# # # # def events():
# # # #     return render_template("events.html")
# # # # event_management/blueprints/main.py

# # # from flask import Blueprint, render_template, session, redirect, url_for, flash
# # # from db import close_db_connection  # Make sure this function exists

# # # main_bp = Blueprint("main", __name__, template_folder="../../templates")

# # # # Close DB connection after each request
# # # @main_bp.teardown_request
# # # def teardown_main(exception):
# # #     close_db_connection()

# # # # --------------------------
# # # # Public Routes
# # # # --------------------------

# # # # Home page (default)
# # # @main_bp.route("/")
# # # def index():
# # #     return render_template("home.html")

# # # # --------------------------
# # # # Protected Routes (login required)
# # # # --------------------------

# # # # Dashboard
# # # # @main_bp.route("/dashboard")
# # # # def dashboard():
# # # #     if "user_id" not in session:
# # # #         flash("Please log in to access the dashboard.", "warning")
# # # #         return redirect(url_for("auth.login"))

# # # #     username = session.get("username", "User")
# # # #     return render_template("dashboard.html", username=username)
# # # # from flask import Blueprint, render_template, session, redirect, url_for

# # # # main_bp = Blueprint('main', __name__)

# # # @main_bp.route("/dashboard")
# # # def user_dashboard():
# # #     if session.get("user_id"):
# # #         return render_template("participant/dashboard.html", user=session["username"])
# # #     return redirect(url_for("auth.login"))

# # # @main_bp.route("/admin/dashboard")
# # # def admin_dashboard():
# # #     if session.get("user_id") and session.get("email") == "admin@site.com":
# # #         return render_template("admin/dashboard.html", user=session["username"])
# # #     return redirect(url_for("auth.login"))


# # # # Events
# # # @main_bp.route("/events")
# # # def events():
# # #     if "user_id" not in session:
# # #         flash("Please log in to view events.", "warning")
# # #         return redirect(url_for("auth.login"))

# # #     # TODO: Fetch events from DB later
# # #     return render_template("events.html")
# # from flask import Blueprint, render_template, session, redirect, url_for
# # from db import close_db_connection  

# # main_bp = Blueprint("main", __name__, template_folder="../../templates")

# # @main_bp.teardown_request
# # def teardown_main(exception):
# #     close_db_connection()

# # # Home page
# # @main_bp.route("/")
# # def index():
# #     return render_template("home.html")

# # # User dashboard
# # @main_bp.route("/dashboard")
# # def user_dashboard():
# #     if session.get("user_id") and session.get("email") != "admin@site.com":
# #         return render_template("participant/dashboard.html", user=session["username"])
# #     return redirect(url_for("auth.login"))

# # # Admin dashboard
# # @main_bp.route("/admin/dashboard")
# # def admin_dashboard():
# #     if session.get("user_id") and session.get("email") == "admin@site.com":
# #         return render_template("admin/dashboard.html", user=session["username"])
# #     return redirect(url_for("auth.login"))

# # # Events
# # @main_bp.route("/events")
# # def events():
# #     if "user_id" not in session:
# #         return redirect(url_for("auth.login"))
# #     return render_template("events.html")
# from flask import Blueprint, render_template, session, redirect, url_for 
# from db import close_db_connection , get_db_connection 
# from datetime import datetime

# main_bp = Blueprint("main", __name__, template_folder="../../templates")

# @main_bp.teardown_request
# def teardown_main(exception):
#     close_db_connection()

# # Public Routes
# @main_bp.route("/")
# def index():
#     return render_template("home.html")
# @main_bp.route("/dashboard")
# def user_dashboard():
#     if "user_id" not in session:
#         return redirect(url_for("auth.login"))
    
#     # Get database connection
#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)
    
#     # Get current date
#     today = datetime.now().strftime("%Y-%m-%d")
    
#     try:
#         # Fetch ALL events (for normal user dashboard)
#         cursor.execute("""
#             SELECT * FROM events 
#             WHERE DATE(event_date) >= %s 
#             ORDER BY event_date ASC
#         """, (today,))
#         upcoming_events = cursor.fetchall()
        
#         cursor.execute("""
#             SELECT * FROM events 
#             WHERE DATE(event_date) < %s 
#             ORDER BY event_date DESC
#         """, (today,))
#         completed_events = cursor.fetchall()
        
#     except Exception as e:
#         print(f"❌ Database error: {e}")
#         upcoming_events = []
#         completed_events = []
    
#     finally:
#         cursor.close()
#         conn.close()

#     # ✅ Now pass events to template
#     return render_template("dashboard.html", 
#                          user=session["username"],
#                          upcoming_events=upcoming_events,
#                          completed_events=completed_events)


# # Protected Routes (login required)
# # @main_bp.route("/dashboard")
# # def user_dashboard():
# #     if session.get("user_id"):
# #         return render_template("dashboard.html", user=session["username"])
# #     return redirect(url_for("auth.login"))
# # from datetime import datetime
# # from flask import render_template, session, redirect, url_for

# # @main_bp.route("/dashboard")
# # def user_dashboard():
# #     if "user_id" not in session:
# #         return redirect(url_for("auth.login"))
    
# #     # Get database connection
# #     conn = get_db_connection()
# #     cursor = conn.cursor(dictionary=True)
    
# #     # Get current date
# #     today = datetime.now().strftime("%Y-%m-%d")
    
# #     try:
# #         # Fetch ALL events (for normal user dashboard)
# #         cursor.execute("""
# #             SELECT * FROM events 
# #             WHERE DATE(event_date) >= %s 
# #             ORDER BY event_date ASC
# #         """, (today,))
# #         upcoming_events = cursor.fetchall()
        
# #         cursor.execute("""
# #             SELECT * FROM events 
# #             WHERE DATE(event_date) < %s 
# #             ORDER BY event_date DESC
# #         """, (today,))
# #         completed_events = cursor.fetchall()
        
# #     except Exception as e:
# #         print(f"❌ Database error: {e}")
# #         upcoming_events = []
# #         completed_events = []
    
# #     finally:
# #         cursor.close()
# #         conn.close()

# #     # ✅ Now pass events to template
# #     return render_template("dashboard.html", 
# #                          user=session["username"],
# #                          upcoming_events=upcoming_events,
# #                          completed_events=completed_events)
# # # from datetime import datetime
# # # from flask import Flask, render_template, session, redirect, url_for
# # # import mysql.connector

# # # app = Flask(__name__)
# # # app.secret_key = 'your_secret_key'  # Change this!

# # # # Database configuration
# # # app.config['DB_HOST'] = 'localhost'
# # # app.config['DB_USER'] = 'your_username'
# # # app.config['DB_PASSWORD'] = 'your_password'
# # # app.config['DB_NAME'] = 'your_database_name'

# # # def get_db_connection():
# # #     conn = mysql.connector.connect(
# # #         host=app.config['DB_HOST'],
# # #         user=app.config['DB_USER'],
# # #         password=app.config['DB_PASSWORD'],
# # #         database=app.config['DB_NAME']
# # #     )
# # #     return conn

# # # @app.route("/dashboard")
# # # def user_dashboard():
# # #     if "user_id" not in session:
# # #         return redirect(url_for("login"))
    
# # #     conn = get_db_connection()
# # #     cursor = conn.cursor(dictionary=True)
    
# # #     today = datetime.now().strftime("%Y-%m-%d")
    
# # #     try:
# # #         # Fetch upcoming events
# # #         cursor.execute("""
# # #             SELECT * FROM events 
# # #             WHERE DATE(event_date) >= %s 
# # #             ORDER BY event_date ASC
# # #         """, (today,))
# # #         upcoming_events = cursor.fetchall()
        
# # #         # Fetch completed events
# # #         cursor.execute("""
# # #             SELECT * FROM events 
# # #             WHERE DATE(event_date) < %s 
# # #             ORDER BY event_date DESC
# # #         """, (today,))
# # #         completed_events = cursor.fetchall()
        
# # #     except Exception as e:
# # #         print(f"Database error: {e}")
# # #         upcoming_events = []
# # #         completed_events = []
    
# # #     finally:
# # #         cursor.close()
# # #         conn.close()

# # #     return render_template("dashboard.html", 
# # #                          username=session["username"],
# # #                          upcoming_events=upcoming_events,
# # #                          completed_events=completed_events)

# # # NEW CODE - Event Details Route
# # # @main_bp.route("/event_details/<int:event_id>")
# # # def event_details(event_id):
# # #     if "user_id" not in session:
# # #         return redirect(url_for("login"))
    
# # #     conn = get_db_connection()
# # #     cursor = conn.cursor(dictionary=True)
    
# # #     try:
# # #         # Fetch event details with organizer info
# # #         cursor.execute("""
# # #             SELECT e.*, u.username as organizer_name 
# # #             FROM events e 
# # #             JOIN users u ON e.organizer_id = u.id 
# # #             WHERE e.id = %s
# # #         """, (event_id,))
# # #         event = cursor.fetchone()
        
# # #         if not event:
# # #             return "Event not found", 404
            
# # #         # Check event status (upcoming or completed)
# # #         today = datetime.now().date()
# # #         event_date = event['event_date'].date() if isinstance(event['event_date'], datetime) else event['event_date']
# # #         event['status'] = 'upcoming' if event_date >= today else 'completed'
        
# # #         # Get attendee count
# # #         cursor.execute("SELECT COUNT(*) as count FROM event_registrations WHERE event_id = %s", (event_id,))
# # #         attendee_count = cursor.fetchone()['count']
# # #         event['attendee_count'] = attendee_count
        
# # #     except Exception as e:
# # #         print(f"Database error: {e}")
# # #         return "Error fetching event details", 500
        
# # #     finally:
# # #         cursor.close()
# # #         conn.close()
    
# #     return render_template("event_details.html", event=event)



# # Events
# @main_bp.route("/events")
# def events():
#     if "user_id" not in session:
#         return redirect(url_for("auth.login"))

#     # TODO: Fetch events from DB later
#     return render_template("events.html")
from flask import Blueprint, render_template, session, redirect, url_for ,flash
from db import close_db_connection , get_db_connection 
from datetime import datetime

main_bp = Blueprint("main", __name__, template_folder="../../templates")

@main_bp.teardown_request
def teardown_main(exception):
    close_db_connection()

# Public Routes
@main_bp.route("/")
def index():
    return render_template("home.html")

# Protected Routes (login required)
# @main_bp.route("/dashboard")
# def user_dashboard():
#     if session.get("user_id"):
#         return render_template("dashboard.html", user=session["username"])
#     return redirect(url_for("auth.login"))
# from datetime import datetime
# from flask import render_template, session, redirect, url_for

@main_bp.route("/dashboard")
def user_dashboard():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    
    # Get database connection
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Get current date
    today = datetime.now().strftime("%Y-%m-%d")
    
    try:
        # Fetch ALL events (for normal user dashboard)
        cursor.execute("""
            SELECT * FROM events 
            WHERE DATE(event_date) >= %s 
            ORDER BY event_date ASC
        """, (today,))
        upcoming_events = cursor.fetchall()
        
        cursor.execute("""
            SELECT * FROM events 
            WHERE DATE(event_date) < %s 
            ORDER BY event_date DESC
        """, (today,))
        completed_events = cursor.fetchall()
        
    except Exception as e:
        print(f"❌ Database error: {e}")
        upcoming_events = []
        completed_events = []
    
    finally:
        cursor.close()
        conn.close()

    # ✅ Now pass events to template
    return render_template("dashboard.html", 
                         user=session["username"],
                         upcoming_events=upcoming_events,
                         completed_events=completed_events)
@main_bp.route("/event_details/<int:event_id>")
def event_details(event_id):
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM events WHERE event_id = %s", (event_id,))

    event = cursor.fetchone()

    print("DEBUG EVENT:", event)   # 👈 add this line

    cursor.close()
    conn.close()

    if not event:
        return "Event not found", 404

    return render_template("view.html", event=event)
# main_bp.route("/register_event/<int:event_id>")
# def register_event(event_id):
#     if "user_id" not in session:
#         return redirect(url_for("auth.login"))

#     user_id = session["user_id"]

#     conn = get_db_connection()
#     cursor = conn.cursor()

#     # Check if already registered
#     cursor.execute("SELECT * FROM event_registrations WHERE user_id = %s AND event_id = %s", (user_id, event_id))
#     existing_reg = cursor.fetchone()

#     if not existing_reg:
#         # Insert new registration
#         cursor.execute(
#             "INSERT INTO event_registrations (user_id, event_id, registration_date) VALUES (%s, %s, NOW())",
#             (user_id, event_id)
#         )
#         conn.commit()

#     cursor.close()
#     conn.close()

#     # Redirect to Volunteer Dashboard (or my-tasks.html)
#     return redirect(url_for("volunteer.volunteer_dashboard"))  # Change to your actual route
# @main_bp.route("/register_event/<int:event_id>")
# def register_event(event_id):
#     if "user_id" not in session:
#         return redirect(url_for("auth.login"))

#     user_id = session["user_id"]

#     conn = get_db_connection()
#     cursor = conn.cursor()

#     # Check if already registered
#     cursor.execute("SELECT * FROM event_registrations WHERE user_id = %s AND event_id = %s", (user_id, event_id))
#     existing_reg = cursor.fetchone()

#     if not existing_reg:
#         # Insert new registration
#         cursor.execute(
#             "INSERT INTO event_registrations (user_id, event_id, registration_date) VALUES (%s, %s, NOW())",
#             (user_id, event_id)
#         )
#         conn.commit()

#     cursor.close()
#     conn.close()

#     # Redirect to Volunteer Dashboard
#     return redirect(url_for("volunteer.volunteer_dashboard"))
# @main_bp.route("/register_event/<int:event_id>")
# def register_event(event_id):
#     # if "id" not in session:
#     #     return redirect(url_for("auth.login"))

#     user_id = session["id"]
#     conn = get_db_connection()
#     cursor = conn.cursor()

#     # Check if already registered
#     cursor.execute("SELECT * FROM event_registrations WHERE user_id = %s AND event_id = %s", (user_id, event_id))
#     existing_reg = cursor.fetchone()

#     if not existing_reg:
#         # Get user details for volunteer table
#         cursor.execute("SELECT name, email, phone FROM users WHERE id = %s", (user_id,))
#         user = cursor.fetchone()
        
#         if user:
#             # Insert into volunteer table (if not exists)
#             cursor.execute("""
#                 INSERT IGNORE INTO volunteer (id, name, email, phone, event_id) 
#                 VALUES (%s, %s, %s, %s, %s)
#             """, (user_id, user['name'], user['email'], user['phone'], event_id))
            
#             # Insert into event_registrations
#             cursor.execute(
#                 "INSERT INTO event_registrations (id, event_id, registration_date) VALUES (%s, %s, NOW())",
#                 (user_id, event_id)
#             )
#             conn.commit()

#     cursor.close()
#     conn.close()

#     return redirect(url_for("volunteer.volunteer_dashboard"))
# @main_bp.route("/register_event/<int:event_id>")
# def register_event(event_id):
#     if "user_id" not in session:
#         return redirect(url_for("auth.login"))

#     user_id = session["user_id"]
#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)

#     # Check if already registered
#     cursor.execute("SELECT * FROM event_registrations WHERE user_id = %s AND event_id = %s", (user_id, event_id))
#     existing_reg = cursor.fetchone()

#     if not existing_reg:
#         # Get user details
#         cursor.execute("SELECT name, email, phone FROM users WHERE id = %s", (user_id,))
#         user = cursor.fetchone()

#         if user:
#             cursor.execute("""
#                 INSERT IGNORE INTO volunteer (id, name, email, phone, event_id)
#                 VALUES (%s, %s, %s, %s, %s)
#             """, (user_id, user['name'], user['email'], user['phone'], event_id))

#             cursor.execute(
#                 "INSERT INTO event_registrations (user_id, event_id, registration_date) VALUES (%s, %s, NOW())",
#                 (user_id, event_id)
#             )
#             conn.commit()

#     cursor.close()
#     conn.close()

#     return redirect(url_for("volunteer.volunteer_dashboard"))




# Events
@main_bp.route("/events")
def events():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    # TODO: Fetch events from DB later
    return render_template("events.html")
# This code goes in your main blueprint file (main.py)

# @main_bp.route('/register_volunteer/<int:event_id>')
# def register_as_volunteer(event_id):
#     print("\n--- Route: /register_volunteer ---") # New Print

#     if "user_id" not in session:
#         print("DEBUG: User is not logged in. Redirecting to login page.") # New Print
#         flash("Please log in to register.", "warning")
#         return redirect(url_for("auth.login"))

#     user_id = session["user_id"]
#     print(f"DEBUG: Found user_id in session: {user_id}") # New Print

#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)

#     try:
#         print(f"DEBUG: Preparing to update role for user_id: {user_id}") # New Print
        
#         # This is the command that is likely failing.
#         cursor.execute("UPDATE users SET role = 'volunteer' WHERE id = %s", (user_id,))
        
#         conn.commit()
#         print(f"SUCCESS: Database commit successful. User {user_id} should now have role 'volunteer'.") # New Print
        
#         flash("Congratulations! You are now a volunteer. Welcome to the dashboard!", "success")

#     except Exception as e:
#         conn.rollback()
#         print(f"--- DATABASE ERROR ---") # New Print
#         print(f"The UPDATE command failed. Error: {e}") # New Print
#         print("----------------------")
#         flash(f"An error occurred: {e}", "danger")
#         return redirect(url_for('main.event_details', event_id=event_id))
#     finally:
#         cursor.close()
#         conn.close()

#     print("DEBUG: Redirecting to volunteer.volunteer_dashboard...") # New Print
#     return redirect(url_for('volunteer.volunteer_dashboard'))



# This code goes in your main blueprint file (main.py)

# This code REPLACES the existing function in your main.py file.

@main_bp.route('/register_volunteer/<int:event_id>')
def register_as_volunteer(event_id):
    if "user_id" not in session:
        flash("Please log in to register.", "warning")
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]
    conn = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # --- STEP 1: Update the user's role in the 'users' table ---
        update_query = "UPDATE users SET role = 'volunteer' WHERE id = %s"
        cursor.execute(update_query, (user_id,))

        # --- STEP 2: Insert the new volunteer record using your working query ---
        # Using INSERT IGNORE is safer; it won't crash if the record already exists.
        insert_query = """
            INSERT IGNORE INTO volunteers (user_id, name, email, password_hash, phone)
            SELECT 
                id, 
                CONCAT(first_name, ' ', last_name), 
                email, 
                password_hash, 
                phone 
            FROM users 
            WHERE id = %s
        """
        cursor.execute(insert_query, (user_id,))
        
        # --- STEP 3: THIS IS THE MOST IMPORTANT LINE ---
        # This saves all the changes to the database permanently.
        conn.commit()
        
        flash("Congratulations! You are now registered as a volunteer!", "success")

    except Exception as e:
        if conn:
            # If any error happens, cancel all changes.
            conn.rollback() 
        print(f"DATABASE ERROR during volunteer registration: {e}")
        flash("A database error occurred. Could not complete registration.", "danger")
        return redirect(url_for('main.event_details', event_id=event_id))
    
    finally:
        # Always close the connection.
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

    # --- STEP 4: Redirect to the volunteer dashboard ---
    return redirect(url_for('volunteer.volunteer_dashboard'))
