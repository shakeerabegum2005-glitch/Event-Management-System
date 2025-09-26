
from flask import Blueprint, render_template, request, redirect, url_for, session, current_app
from werkzeug.security import generate_password_hash, check_password_hash
import mysql.connector
from db import get_db_connection, close_db_connection

auth_bp = Blueprint('auth', __name__, template_folder='../templates/auth')

@auth_bp.teardown_request
def teardown_auth(exception):
    close_db_connection()

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    form_data = {}

    if request.method == 'POST':
        form_data = request.form

        first_name = form_data.get('firstName')
        last_name = form_data.get('lastName')
        username = form_data.get('username')
        email = form_data.get('email')
        password = form_data.get('password')
        confirm_password = form_data.get('confirmPassword')
        phone = form_data.get('phone')

        if not all([first_name, last_name, username, email, password, confirm_password]):
            return render_template('register.html', form_data=form_data)

        if password != confirm_password:
            return render_template('register.html', form_data=form_data)

        hashed_pw = generate_password_hash(password)

        conn = get_db_connection()
        if conn is None:
            return render_template('register.html', form_data=form_data)

        cursor = conn.cursor(dictionary=True)

        try:
            cursor.execute("SELECT * FROM users WHERE email=%s OR username=%s", (email, username))
            existing_user = cursor.fetchone()
            if existing_user:
                return render_template('register.html', form_data=form_data)

            cursor.execute(
                """
                INSERT INTO users (first_name, last_name, username, email, password_hash, phone)
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (first_name, last_name, username, email, hashed_pw, phone)
            )
            conn.commit()

            return redirect(url_for('auth.login'))

        except mysql.connector.Error as err:
            conn.rollback()
            current_app.logger.error(f"Database error during registration: {err}")
            return render_template('register.html', form_data=form_data)

        finally:
            if cursor:
                cursor.close()

    return render_template('register.html', form_data=form_data)


# ✅ Updated login with hardcoded admin check
# @auth_bp.route("/login", methods=["GET", "POST"])
# def login():
#     if request.method == "POST":
#         email = request.form.get("email")
#         password = request.form.get("password")

#         if not email or not password:
#             return render_template("auth/login.html", email=email)

#         # 🔑 Hardcoded admin
#         if email == "admin@site.com" and password == "admin123":
#             session["user_id"] = 0   # dummy id
#             session["username"] = "Admin"
#             session["email"] = email
#             session["role"] = "admin"
#             return redirect(url_for("admin.admin_dashboard"))
        

#         # 🔑 Else check DB for normal user
#         conn = get_db_connection()
#         if conn is None:
#             return render_template("auth/login.html", email=email)

#         cursor = conn.cursor(dictionary=True)
#         user = None
#         try:
#             cursor.execute(
#                 "SELECT id, username, email, password_hash FROM users WHERE email=%s",
#                 (email,),
#             )
#             user = cursor.fetchone()
#         except mysql.connector.Error:
#             return render_template("auth/login.html", email=email)
#         finally:
#             if cursor: cursor.close()
#             if conn: conn.close()

#         if user and check_password_hash(user["password_hash"], password):
#             session["user_id"] = user["id"]
#             session["username"] = user["username"]
#             session["email"] = user["email"]
#             session["role"] = "user"
#             return redirect(url_for("main.user_dashboard"))

#         return render_template("auth/login.html", email=email)

#     return render_template("auth/login.html")
# @auth_bp.route("/login", methods=["GET", "POST"])
# def login():
#     if request.method == "POST":
#         email = request.form.get("email")
#         password = request.form.get("password")

#         if not email or not password:
#             return render_template("auth/login.html", email=email, error="Please enter both email and password")

#         # -------------------------------
#         # 1️⃣ Hardcoded admin login
#         # -------------------------------
#         if email == "admin@site.com" and password == "admin123":
#             session["user_id"] = 0   # dummy id
#             session["username"] = "Admin"
#             session["email"] = email
#             session["role"] = "admin"
#             print("Admin logged in, session:", session)
#             return redirect(url_for("admin.admin_dashboard"))

#         # -------------------------------
#         # 2️⃣ Check normal users
#         # -------------------------------
#         conn = get_db_connection()
#         if conn is None:
#             return render_template("auth/login.html", email=email, error="Database connection failed")

#         cursor = conn.cursor(dictionary=True)
#         user = None
#         volunteer = None
#         try:
#             # Check users table
#             cursor.execute("SELECT id, username, email, password_hash FROM users WHERE email=%s", (email,))
#             user = cursor.fetchone()

#             # Check volunteers table
#             if not user:
#                 cursor.execute("SELECT volunteer_id, name, email, password_hash FROM volunteers WHERE email=%s", (email,))
#                 volunteer = cursor.fetchone()

#         except Exception as e:
#             print("Login DB error:", e)
#             return render_template("auth/login.html", email=email, error="Database query error")
#         finally:
#             if cursor: cursor.close()
#             if conn: conn.close()

#         # -------------------------------
#         # 3️⃣ Handle normal user login
#         # -------------------------------
#         if user and check_password_hash(user["password_hash"], password):
#             session["user_id"] = user["id"]
#             session["username"] = user["username"]
#             session["email"] = user["email"]
#             session["role"] = "user"
#             print("User logged in, session:", session)
#             return redirect(url_for("main.user_dashboard"))

#         # -------------------------------
#         # 4️⃣ Handle volunteer login
#         # -------------------------------
#         if volunteer and check_password_hash(volunteer["password_hash"], password):
#             session["volunteer_id"] = volunteer["volunteer_id"]
#             session["volunteer_name"] = volunteer["name"]
#             session["email"] = volunteer["email"]
#             session["role"] = "volunteer"
#             print("Volunteer logged in, session:", session)
#             return redirect(url_for("volunteer_bp.dashboard"))

#         # -------------------------------
#         # 5️⃣ Login failed
#         # -------------------------------
#         print("Login failed for email:", email)
#         return render_template("auth/login.html", email=email, error="Invalid credentials")

#     # GET request
#     return render_template("auth/login.html")
# from flask import Blueprint, render_template, request, session, redirect, url_for
# from werkzeug.security import check_password_hash
# from db import get_db_connection

# auth_bp = Blueprint("auth", __name__, template_folder="templates/auth")

# @auth_bp.route("/login", methods=["GET", "POST"])
# def login():
#     if request.method == "POST":
#         email = request.form.get("email")
#         password = request.form.get("password")

#         if not email or not password:
#             return render_template("auth/login.html", email=email, error="Please enter both email and password")

#         # ✅ Hardcoded admin login
#         if email == "admin@site.com" and password == "admin123":
#             session["user_id"] = 0
#             session["username"] = "Admin"
#             session["email"] = email
#             session["role"] = "admin"
#             print("Admin logged in, session:", dict(session))
#             return redirect(url_for("admin.admin_dashboard"))

#         conn = get_db_connection()
#         if not conn:
#             return render_template("auth/login.html", email=email, error="Database connection failed")
#         cursor = conn.cursor(dictionary=True)

#         try:
#             # ✅ Check normal users table
#             cursor.execute("SELECT id, username, email, password_hash FROM users WHERE email=%s", (email,))
#             user = cursor.fetchone()

#             # ✅ Check volunteers table
#             volunteer = None
#             if not user:
#                 cursor.execute("SELECT volunteer_id, name, email, password_hash FROM volunteers WHERE email=%s", (email,))
#                 volunteer = cursor.fetchone()

#         except Exception as e:
#             print("Login DB error:", e)
#             return render_template("auth/login.html", email=email, error="Database query error")
#         finally:
#             cursor.close()
#             conn.close()

#         # ✅ User login
#         if user and check_password_hash(user["password_hash"], password):
#             session["user_id"] = user["id"]
#             session["username"] = user["username"]
#             session["email"] = user["email"]
#             session["role"] = "user"
#             print("User logged in, session:", dict(session))
#             return redirect(url_for("main.user_dashboard"))

#         # ✅ Volunteer login
#         if volunteer and check_password_hash(volunteer["password_hash"], password):
#             session["volunteer_id"] = volunteer["volunteer_id"]
#             session["volunteer_name"] = volunteer["name"]
#             session["email"] = volunteer["email"]
#             session["role"] = "volunteer"
#             print("Volunteer logged in, session:", dict(session))
#             return redirect(url_for("volunteer.volunteer_dashboard"))   # 👈 redirect to tasks page

#         # ❌ Login failed
#         return render_template("auth/login.html", email=email, error="Invalid credentials")

#     return render_template("auth/login.html")
# @auth_bp.route("/login", methods=["GET", "POST"])
# def login():
#     if request.method == "POST":
#         email = request.form.get("email")
#         password = request.form.get("password")

#         if not email or not password:
#             return render_template("auth/login.html", email=email, error="Please enter both email and password")

#         # ✅ Hardcoded admin login
#         if email == "admin@site.com" and password == "admin123":
#             session["user_id"] = 0
#             session["username"] = "Admin"
#             session["email"] = email
#             session["role"] = "admin"
#             print("Admin logged in, session:", dict(session))
#             return redirect(url_for("admin.admin_dashboard"))

#         conn = get_db_connection()
#         if not conn:
#             return render_template("auth/login.html", email=email, error="Database connection failed")
#         cursor = conn.cursor(dictionary=True)

#         try:
#             # ✅ Check normal users table
#             cursor.execute("SELECT id, username, email, password_hash FROM users WHERE email=%s", (email,))
#             user = cursor.fetchone()

#             # ✅ Check volunteers table (fix column name → id not volunteer_id)
#             volunteer = None
#             if not user:
#                 cursor.execute("SELECT id, name, email, password_hash FROM volunteers WHERE email=%s", (email,))
#                 volunteer = cursor.fetchone()

#         except Exception as e:
#             print("Login DB error:", e)
#             return render_template("auth/login.html", email=email, error="Database query error")
#         finally:
#             cursor.close()
#             conn.close()

#         # ✅ User login
#         if user and check_password_hash(user["password_hash"], password):
#             session["user_id"] = user["id"]
#             session["username"] = user["username"]
#             session["email"] = user["email"]
#             session["role"] = "user"
#             print("User logged in, session:", dict(session))
#             return redirect(url_for("main.user_dashboard"))

#         # ✅ Volunteer login
#         if volunteer and check_password_hash(volunteer["password_hash"], password):
#             session["volunteer_id"] = volunteer["id"]     # 👈 fix here
#             session["volunteer_name"] = volunteer["name"]
#             session["email"] = volunteer["email"]
#             session["role"] = "volunteer"
#             print("Volunteer logged in, session:", dict(session))
#             return redirect(url_for("volunteer.volunteer_dashboard"))

#         # ❌ Login failed
#         return render_template("auth/login.html", email=email, error="Invalid credentials")

#     return render_template("auth/login.html")
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        if not email or not password:
            return render_template("auth/login.html", email=email, error="Enter both email and password")

        # Admin login
        if email == "admin@site.com" and password == "admin123":
            session["user_id"] = 0
            session["username"] = "Admin"
            session["email"] = email
            session["role"] = "admin"
            return redirect(url_for("admin.admin_dashboard"))

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        try:
            # Normal users
            cursor.execute("SELECT id, username, email, password_hash FROM users WHERE email=%s", (email,))
            user = cursor.fetchone()

            # Volunteers
            volunteer = None
            if not user:
                cursor.execute("SELECT volunteer_id, name, email, password_hash FROM volunteers WHERE email=%s", (email,))
                volunteer = cursor.fetchone()

        finally:
            cursor.close()
            conn.close()

        # ✅ User login
        if user and check_password_hash(user["password_hash"], password):
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["email"] = user["email"]
            session["role"] = "user"
            return redirect(url_for("main.user_dashboard"))

        # ✅ Volunteer login
        if volunteer and check_password_hash(volunteer["password_hash"], password):
            session["volunteer_id"] = volunteer["volunteer_id"]
            session["volunteer_name"] = volunteer["name"]
            session["email"] = volunteer["email"]
            session["role"] = "volunteer"
            return redirect(url_for("volunteer.volunteer_dashboard"))

        # Invalid credentials
        return render_template("auth/login.html", email=email, error="Invalid credentials")

    return render_template("auth/login.html")


# Make sure you have these imports at the top of your auth blueprint file
# from flask import render_template, request, redirect, url_for, session, Blueprint
# from werkzeug.security import check_password_hash
# # You will also need your database connection helper
# # from ..db import get_db_connection 

# # Assuming your blueprint is defined like this:
# auth_bp = Blueprint('auth', __name__)


# @auth_bp.route("/login", methods=["GET", "POST"])
# def login():
#     if request.method == "POST":
#         email = request.form.get("email")
#         password = request.form.get("password")

#         if not email or not password:
#             return render_template("auth/login.html", email=email, error="Please enter both email and password")

#         # Hardcoded admin login
#         if email == "admin@site.com" and password == "admin123":
#             session.clear() # Clear any previous session data
#             session["user_id"] = 0
#             session["username"] = "Admin"
#             session["email"] = email
#             session["role"] = "admin"
#             print("Admin logged in, session:", dict(session))
#             return redirect(url_for("admin.admin_dashboard"))

#         conn = get_db_connection()
#         if not conn:
#             return render_template("auth/login.html", email=email, error="Database connection failed")
#         cursor = conn.cursor(dictionary=True)

#         try:
#             # Check normal users table first
#             cursor.execute("SELECT id, username, email, password_hash FROM users WHERE email=%s", (email,))
#             user = cursor.fetchone()

#             # If not a user, check volunteers table
#             volunteer = None
#             if not user:
#                 cursor.execute("SELECT volunteer_id, name, email, password_hash FROM volunteers WHERE email=%s", (email,))
#                 volunteer = cursor.fetchone()

#         except Exception as e:
#             print("Login DB error:", e)
#             return render_template("auth/login.html", email=email, error="Database query error")
#         finally:
#             cursor.close()
#             conn.close()

#         # Process User login
#         if user and check_password_hash(user["password_hash"], password):
#             session.clear()
#             session["user_id"] = user["id"]
#             session["username"] = user["username"]
#             session["email"] = user["email"]
#             session["role"] = "user"
#             print("User logged in, session:", dict(session))
#             return redirect(url_for("main.user_dashboard"))

#         # Process Volunteer login
#         if volunteer and check_password_hash(volunteer["password_hash"], password):
#             session.clear()
#             session["volunteer_id"] = volunteer["volunteer_id"]
            
#             # --- CORRECTED LINE ---
#             # Use 'username' as the session key to match the template {{ session['username'] }}
#             session["username"] = volunteer["name"]
            
#             session["email"] = volunteer["email"]
#             session["role"] = "volunteer"
#             print("Volunteer logged in, session:", dict(session))
#             return redirect(url_for("volunteer.my_tasks"))

#         # If neither login was successful, return an error
#         return render_template("auth/login.html", email=email, error="Invalid email or password")

#     # For a GET request, just show the login page
#     return render_template("auth/login.html")
# @auth_bp.route("/login", methods=["GET", "POST"])
# def login():
#     if request.method == "POST":
#         email = request.form.get("email")
#         password = request.form.get("password")

#         if not email or not password:
#             return render_template("auth/login.html", email=email, error="Please enter both email and password")

#         # Hardcoded admin login
#         if email == "admin@site.com" and password == "admin123":
#             session.clear()  # Clear any previous session data
#             session["user_id"] = 0
#             session["username"] = "Admin"
#             session["email"] = email
#             session["role"] = "admin"
#             print("Admin logged in, session:", dict(session))
#             return redirect(url_for("admin.admin_dashboard"))

#         conn = get_db_connection()
#         if not conn:
#             return render_template("auth/login.html", email=email, error="Database connection failed")
#         cursor = conn.cursor(dictionary=True)

#         try:
#             # ✅ Check normal users table
#             cursor.execute("SELECT id, username, email, password_hash FROM users WHERE email=%s", (email,))
#             user = cursor.fetchone()

#             volunteer = None
#             participant = None

#             # ✅ Check volunteers table if not a user
#             if not user:
#                 cursor.execute("SELECT volunteer_id, name, email, password_hash FROM volunteers WHERE email=%s", (email,))
#                 volunteer = cursor.fetchone()

#             # ✅ Check participants table if not user/volunteer
#             if not user and not volunteer:
#                 cursor.execute("SELECT participant_id, name, email, password_hash FROM participants WHERE email=%s", (email,))
#                 participant = cursor.fetchone()

#         except Exception as e:
#             print("Login DB error:", e)
#             return render_template("auth/login.html", email=email, error="Database query error")
#         finally:
#             cursor.close()
#             conn.close()

#         # ✅ Process User login
#         if user and check_password_hash(user["password_hash"], password):
#             session.clear()
#             session["user_id"] = user["id"]
#             session["username"] = user["username"]
#             session["email"] = user["email"]
#             session["role"] = "user"
#             print("User logged in, session:", dict(session))
#             return redirect(url_for("main.user_dashboard"))

#         # ✅ Process Volunteer login
#         if volunteer and check_password_hash(volunteer["password_hash"], password):
#             session.clear()
#             session["volunteer_id"] = volunteer["volunteer_id"]
#             session["username"] = volunteer["name"]
#             session["email"] = volunteer["email"]
#             session["role"] = "volunteer"
#             print("Volunteer logged in, session:", dict(session))
#             return redirect(url_for("volunteer.my_tasks"))

#         # ✅ Process Participant login
#         if participant and check_password_hash(participant["password_hash"], password):
#             session.clear()
#             session["participant_id"] = participant["participant_id"]   # 👈 Important
#             session["username"] = participant["name"]
#             session["email"] = participant["email"]
#             session["role"] = "participant"
#             print("Participant logged in, session:", dict(session))
#             return redirect(url_for("participant.dashboard"))  # 👈 mee participant home route

#         # ❌ Invalid login
#         return render_template("auth/login.html", email=email, error="Invalid email or password")

#     # GET request
#     return render_template("auth/login.html")
# @auth_bp.route("/login", methods=["GET", "POST"])
# def login():
#     if request.method == "POST":
#         email = request.form.get("email")
#         password = request.form.get("password")

#         if not email or not password:
#             return render_template(
#                 "auth/login.html",
#                 email=email,
#                 error="Please enter both email and password"
#             )

#         # --- Hard-coded admin login ---
#         if email == "admin@site.com" and password == "admin123":
#             session.clear()
#             session["user_id"] = 0
#             session["username"] = "Admin"
#             session["email"] = email
#             session["role"] = "admin"
#             print("Admin logged in, session:", dict(session))
#             return redirect(url_for("admin.admin_dashboard"))

#         conn = get_db_connection()
#         if not conn:
#             return render_template("auth/login.html", email=email,
#                                    error="Database connection failed")
#         cursor = conn.cursor(dictionary=True)

#         try:
#             # ✅ 1) Check the volunteers table FIRST
#             cursor.execute(
#                 "SELECT volunteer_id, name, email, password_hash "
#                 "FROM volunteers WHERE email=%s",
#                 (email,)
#             )
#             volunteer = cursor.fetchone()

#             user = None
#             participant = None

#             # ✅ 2) Only if not a volunteer, check the users table
#             if not volunteer:
#                 cursor.execute(
#                     "SELECT id, username, email, password_hash "
#                     "FROM users WHERE email=%s",
#                     (email,)
#                 )
#                 user = cursor.fetchone()

#             # ✅ 3) Only if neither volunteer nor user, check participants
#             if not volunteer and not user:
#                 cursor.execute(
#                     "SELECT participant_id, name, email, password_hash "
#                     "FROM participants WHERE email=%s",
#                     (email,)
#                 )
#                 participant = cursor.fetchone()

#         except Exception as e:
#             print("Login DB error:", e)
#             return render_template("auth/login.html",
#                                    email=email,
#                                    error="Database query error")
#         finally:
#             cursor.close()
#             conn.close()
#         # --- Organizer login ---
#           if organizer and check_password_hash(organizer["password_hash"], password):
#             session.clear()
#             session["organizer_id"] = organizer["organizer_id"]
#             session["username"] = organizer["name"]
#             session["email"] = organizer["email"]
#             session["role"] = "organizer"
#             print("Organizer logged in, session:", dict(session))
#             return redirect(url_for("organizer.organizer_dashboard"))
        

#         # --- Volunteer login (checked first) ---
#         if volunteer and check_password_hash(volunteer["password_hash"], password):
#             session.clear()
#             session["volunteer_id"] = volunteer["volunteer_id"]
#             session["username"] = volunteer["name"]
#             session["email"] = volunteer["email"]
#             session["role"] = "volunteer"
#             print("Volunteer logged in, session:", dict(session))
#             return redirect(url_for("volunteer.volunteer_dashboard"))

#         # --- User login ---
#         if user and check_password_hash(user["password_hash"], password):
#             session.clear()
#             session["user_id"] = user["id"]
#             session["username"] = user["username"]
#             session["email"] = user["email"]
#             session["role"] = "user"
#             print("User logged in, session:", dict(session))
#             return redirect(url_for("main.user_dashboard"))

#         # --- Participant login ---
#         if participant and check_password_hash(participant["password_hash"], password):
#             session.clear()
#             session["participant_id"] = participant["participant_id"]
#             session["username"] = participant["name"]
#             session["email"] = participant["email"]
#             session["role"] = "participant"
#             print("Participant logged in, session:", dict(session))
#             return redirect(url_for("participant.dashboard"))

#         # --- Invalid credentials ---
#         return render_template("auth/login.html",
#                                email=email,
#                                error="Invalid email or password")

#     # GET request
#     return render_template("auth/login.html")
# @auth_bp.route("/login", methods=["GET", "POST"])
# def login():
#     if request.method == "POST":
#         email = request.form.get("email")
#         password = request.form.get("password")

#         if not email or not password:
#             return render_template(
#                 "auth/login.html",
#                 email=email,
#                 error="Please enter both email and password"
#             )

#         # --- Hard-coded admin login ---
#         if email == "admin@site.com" and password == "admin123":
#             session.clear()
#             session["user_id"] = 0
#             session["username"] = "Admin"
#             session["email"] = email
#             session["role"] = "admin"
#             print("Admin logged in, session:", dict(session))
#             return redirect(url_for("admin.admin_dashboard"))

#         conn = get_db_connection()
#         if not conn:
#             return render_template("auth/login.html", email=email,
#                                    error="Database connection failed")
#         cursor = conn.cursor(dictionary=True)

#         try:
#             # ✅ 1) Check volunteers
#             cursor.execute(
#                 "SELECT volunteer_id, name, email, password_hash "
#                 "FROM volunteers WHERE email=%s",
#                 (email,)
#             )
#             volunteer = cursor.fetchone()

#             user = None
#             participant = None
#             organizer = None   # <-- added

#             # ✅ 2) If not volunteer, check users
#             if not volunteer:
#                 cursor.execute(
#                     "SELECT id, username, email, password_hash "
#                     "FROM users WHERE email=%s",
#                     (email,)
#                 )
#                 user = cursor.fetchone()

#             # ✅ 3) If not volunteer/user, check participants
#             if not volunteer and not user:
#                 cursor.execute(
#                     "SELECT participant_id, name, email, password_hash "
#                     "FROM participants WHERE email=%s",
#                     (email,)
#                 )
#                 participant = cursor.fetchone()

#             # ✅ 4) If still not found, check organizers
#             if not volunteer and not user and not participant:
#                 cursor.execute(
#                     "SELECT organizer_id, name, email, password_hash "
#                     "FROM organizers WHERE email=%s",
#                     (email,)
#                 )
#                 organizer = cursor.fetchone()

#         except Exception as e:
#             print("Login DB error:", e)
#             return render_template("auth/login.html",
#                                    email=email,
#                                    error="Database query error")
#         finally:
#             cursor.close()
#             conn.close()

#         # --- Organizer login ---
#         if organizer and check_password_hash(organizer["password_hash"], password):
#             session.clear()
#             session["organizer_id"] = organizer["organizer_id"]
#             session["username"] = organizer["name"]
#             session["email"] = organizer["email"]
#             session["role"] = "organizer"
#             print("Organizer logged in, session:", dict(session))
#             return redirect(url_for("organizer.organizer_dashboard"))

#         # --- Volunteer login ---
#         if volunteer and check_password_hash(volunteer["password_hash"], password):
#             session.clear()
#             session["volunteer_id"] = volunteer["volunteer_id"]
#             session["username"] = volunteer["name"]
#             session["email"] = volunteer["email"]
#             session["role"] = "volunteer"
#             print("Volunteer logged in, session:", dict(session))
#             return redirect(url_for("volunteer.volunteer_dashboard"))

#         # --- User login ---
#         if user and check_password_hash(user["password_hash"], password):
#             session.clear()
#             session["user_id"] = user["id"]
#             session["username"] = user["username"]
#             session["email"] = user["email"]
#             session["role"] = "user"
#             print("User logged in, session:", dict(session))
#             return redirect(url_for("main.user_dashboard"))

#         # --- Participant login ---
#         if participant and check_password_hash(participant["password_hash"], password):
#             session.clear()
#             session["participant_id"] = participant["participant_id"]
#             session["username"] = participant["name"]
#             session["email"] = participant["email"]
#             session["role"] = "participant"
#             print("Participant logged in, session:", dict(session))
#             return redirect(url_for("participant.dashboard"))

#         # --- Invalid credentials ---
#         return render_template("auth/login.html",
#                                email=email,
#                                error="Invalid email or password")

#     # GET request
#     return render_template("auth/login.html")


# @auth_bp.route("/login", methods=["GET", "POST"])
# def login():
#     if request.method == "POST":
#         email = request.form.get("email")
#         password = request.form.get("password")

#         if not email or not password:
#             return render_template("auth/login.html", email=email, error="Please enter both email and password")

#         # ✅ Hardcoded admin login
#         if email == "admin@site.com" and password == "admin123":
#             session.clear()
#             session["user_id"] = 0
#             session["username"] = "Admin"
#             session["email"] = email
#             session["role"] = "admin"
#             print("Admin logged in, session:", dict(session))
#             return redirect(url_for("admin.admin_dashboard"))

#         conn = get_db_connection()
#         if not conn:
#             return render_template("auth/login.html", email=email, error="Database connection failed")
#         cursor = conn.cursor(dictionary=True)

#         try:
#             # ✅ Check users
#             cursor.execute("SELECT id, username, email, password_hash FROM users WHERE email=%s", (email,))
#             user = cursor.fetchone()

#             volunteer = None
#             participant = None

#             # ✅ Check volunteers if not user
#             if not user:
#                 cursor.execute("SELECT volunteer_id, name, email, password_hash FROM volunteers WHERE email=%s", (email,))
#                 volunteer = cursor.fetchone()

#             # ✅ Check participants if not user/volunteer
#             if not user and not volunteer:
#                 cursor.execute("""
#                     SELECT participant_id, user_id, name, email, password_hash 
#                     FROM participants WHERE email=%s
#                 """, (email,))
#                 participant = cursor.fetchone()

#         except Exception as e:
#             print("Login DB error:", e)
#             return render_template("auth/login.html", email=email, error="Database query error")
#         finally:
#             cursor.close()
#             conn.close()

#         # ✅ User login
#         if user and check_password_hash(user["password_hash"], password):
#             session.clear()
#             session["user_id"] = user["id"]
#             session["username"] = user["username"]
#             session["email"] = user["email"]
#             session["role"] = "user"
#             print("User logged in, session:", dict(session))
#             return redirect(url_for("main.user_dashboard"))

#         # ✅ Volunteer login
#         if volunteer and check_password_hash(volunteer["password_hash"], password):
#             session.clear()
#             session["volunteer_id"] = volunteer["volunteer_id"]
#             session["username"] = volunteer["name"]
#             session["email"] = volunteer["email"]
#             session["role"] = "volunteer"
#             print("Volunteer logged in, session:", dict(session))
#             return redirect(url_for("volunteer.my_tasks"))

#         # ✅ Participant login (with user_id link)
#         if participant and check_password_hash(participant["password_hash"], password):
#             session.clear()
#             session["participant_id"] = participant["participant_id"]
#             session["user_id"] = participant["user_id"]   # 👈 Link participant to user_id
#             session["username"] = participant["name"]
#             session["email"] = participant["email"]
#             session["role"] = "participant"
#             print("Participant logged in, session:", dict(session))
#             return redirect(url_for("participant.dashboard"))

#         # ❌ Invalid login
#         return render_template("auth/login.html", email=email, error="Invalid email or password")

#     # GET request → show login page
#     return render_template("auth/login.html")






@auth_bp.route('/logout')
def logout():
    session.pop('user_id', None)
    session.pop('username', None)
    session.pop('email', None)
    session.pop('role', None)
    return redirect(url_for('auth.login'))


# @auth_bp.route('/profile')
# def profile():
#     if 'user_id' not in session:
#         return redirect(url_for('auth.login'))
    
#     username = session.get('username', 'Guest')
#     return render_template('profile.html', username=username)
@auth_bp.route('/profile')
def profile():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    
    username = session.get('username', 'Guest')
    email = session.get('email', 'Not Provided')
    
    return render_template('profile.html', username=username, email=email)

