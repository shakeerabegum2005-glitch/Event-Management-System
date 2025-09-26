
# from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
# import random
# import smtplib
# from email.mime.text import MIMEText
# from email.mime.multipart import MIMEMultipart
# from db import get_db_connection, close_db_connection
# from datetime import timedelta, date, datetime

# organizer_bp = Blueprint("organizer", __name__, url_prefix="/organizer")

# # Email Config
# SENDER_EMAIL = "shakeerayarragudi@gmail.com"
# SENDER_PASSWORD = "zdwc ykbo crzp ionh"

# def send_verification_email(to_email, code):
#     subject = "Your EventSphere Verification Code"
#     body = f"Hello!\n\nYour verification code is: {code}\n\nUse this code to verify your email."

#     msg = MIMEMultipart()
#     msg["From"] = SENDER_EMAIL
#     msg["To"] = to_email
#     msg["Subject"] = subject
#     msg.attach(MIMEText(body, "plain"))

#     try:
#         server = smtplib.SMTP("smtp.gmail.com", 587)
#         server.starttls()
#         server.login(SENDER_EMAIL, SENDER_PASSWORD)
#         server.sendmail(SENDER_EMAIL, to_email, msg.as_string())
#         server.quit()
#         print("✅ Email sent successfully!")
#     except Exception as e:
#         print("❌ Error sending email:", e)

# @organizer_bp.route('/becomeorganizer', methods=['GET'])
# def becomeorganizer():
#     return render_template(
#         "organizer/organizer_form.html",
#         full_name=session.get("organizer_full_name"),
#         email=session.get("organizer_email")
#     )

# @organizer_bp.route("/become_organizer", methods=["POST", "GET"])
# def become_organizer():
#     if request.method == "POST":
#         full_name = request.form.get("full_name")
#         email = request.form.get("email")

#         if not email:
#             flash("Email is required", "danger")
#             return render_template("organizer/organizer_form.html", full_name=full_name, email=email)

#         verification_code = str(random.randint(100000, 999999))
#         session["organizer_full_name"] = full_name
#         session["organizer_email"] = email
#         session["organizer_code"] = verification_code

#         send_verification_email(email, verification_code)
#         flash("📩 Verification code sent to your email address.", "success")
#         return redirect(url_for("organizer.verify_email"))

#     return redirect(url_for("organizer.becomeorganizer"))

# @organizer_bp.route("/verify_email", methods=["GET", "POST"])
# def verify_email():
#     email = session.get("organizer_email")
#     if not email:
#         flash("Please fill out the organizer form first.", "warning")
#         return redirect(url_for("organizer.become_organizer"))

#     if request.method == "POST":
#         entered_code = request.form.get("code")
#         correct_code = session.get("organizer_code")

#         if entered_code == correct_code:
#             flash("✅ Email verified successfully! You are now an organizer.", "success")
#             session.pop("organizer_code", None)
#             session["is_organizer"] = True
#             return redirect(url_for("organizer.dashboard"))
#         else:
#             flash("❌ Invalid verification code. Please try again.", "danger")

#     return render_template("organizer/verify_organizer_email.html", email=email)

# @organizer_bp.route("/dashboard")
# def dashboard():
#     if "user_id" not in session:
#         flash("Please log in to access the organizer dashboard.", "warning")
#         return redirect(url_for("auth.login"))

#     if not session.get("is_organizer"):
#         flash("You are not authorized to view the organizer dashboard.", "danger")
#         return redirect(url_for("main.user_dashboard"))

#     return render_template("organizer/dashboard.html", user=session.get("username"))

# # @organizer_bp.route("/create_event", methods=["GET", "POST"])
# # def create_event():
# #     if request.method == "POST":
# #         title = request.form.get("eventTitle")
# #         description = request.form.get("eventDescription")
# #         event_date = request.form.get("eventDate")
# #         event_time = request.form.get("eventTime")
# #         location = request.form.get("eventLocation")
# #         category = request.form.get("eventCategory")
# #         tasks = request.form.get("eventTasks")
# #         status = request.form.get("eventStatus")
# #         volunteers = request.form.get("volunteerRequirement")
# #         organizer_id = session.get("user_id")

# #         conn = get_db_connection()
# #         cursor = conn.cursor()
# #         try:
# #             cursor.execute("""
# #                 INSERT INTO events 
# #                 (title, description, event_date, event_time, location, category, tasks, status, volunteer_required, organizer_id) 
# #                 VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
# #             """, (title, description, event_date, event_time, location, category, tasks, status, volunteers, organizer_id))

# #             conn.commit()
# #             cursor.close()
# #             conn.close()
# #             return jsonify({"success": True})
# #         except Exception as e:
# #             conn.rollback()
# #             cursor.close()
# #             conn.close()
# #             return jsonify({"success": False, "error": str(e)})

# #     return render_template("organizer/create_event.html")
# @organizer_bp.route("/create_event", methods=["GET", "POST"])
# def create_event():
#     if request.method == "POST":
#         title = request.form.get("eventTitle")
#         description = request.form.get("eventDescription")
#         event_date = request.form.get("eventDate")
#         event_time = request.form.get("eventTime")
#         location = request.form.get("eventLocation")
#         category = request.form.get("eventCategory")
#         tasks = request.form.get("eventTasks")   # 👈 comma separated string
#         status = request.form.get("eventStatus")
#         volunteers = request.form.get("volunteerRequirement")
#         organizer_id = session.get("user_id")

#         conn = get_db_connection()
#         cursor = conn.cursor()
#         try:
#             # 1. Save event in events table
#             # cursor.execute("""
#             #     INSERT INTO events 
#             #     (title, description, event_date, event_time, location, category, tasks, status, volunteer_required, organizer_id) 
#             #     VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
#             # """, (title, description, event_date, event_time, location, category, tasks, status, volunteers, organizer_id))
#             cursor.execute("""
#     INSERT INTO events 
#     (title, description, event_date, event_time, location, category, tasks, status, volunteers_needed, organizer_id) 
#     VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
# """, (title, description, event_date, event_time, location, category, tasks, status, volunteers, organizer_id))


#             conn.commit()
#             event_id = cursor.lastrowid   # 👈 get created event id

#             # 2. Save tasks in volunteer_tasks table
#             if tasks:
#                 task_list = [t.strip() for t in tasks.split(",") if t.strip()]
#                 for task in task_list:
#                     cursor.execute("""
#                         INSERT INTO volunteer_tasks (event_id, task_description, status, hours_contributed)
#                         VALUES (%s, %s, %s, %s)
#                     """, (event_id, task, "assigned", 0))

#             conn.commit()
#             cursor.close()
#             conn.close()
#             return jsonify({"success": True})

#         except Exception as e:
#             conn.rollback()
#             cursor.close()
#             conn.close()
#             return jsonify({"success": False, "error": str(e)})

#     return render_template("organizer/create_event.html")


# @organizer_bp.route("/volunteers")
# def volunteers():
#     return render_template("organizer/volunteers.html")

# # @organizer_bp.route("/participants")
# # def participants():
# #     return render_template("organizer/participants.html")

# @organizer_bp.route("/dashboard_data")
# def dashboard_data():
#     db = get_db_connection()
#     cursor = db.cursor(dictionary=True)

#     organizer_id = session.get("user_id")
#     if not organizer_id:
#         return jsonify({"error": "Not logged in"}), 401

#     # Get all events for the organizer
#     cursor.execute("SELECT * FROM events WHERE organizer_id = %s", (organizer_id,))
#     events = cursor.fetchall()

#     # Format dates and times for JSON serialization
#     for e in events:
#         if "event_date" in e and e["event_date"]:
#             e["event_date"] = e["event_date"].isoformat()
#         if "event_time" in e and e["event_time"]:
#             # Convert timedelta to string
#             e["event_time"] = str(e["event_time"])
#         if "created_at" in e and e["created_at"]:
#             e["created_at"] = e["created_at"].isoformat()

#     # Get total participants for the organizer's events
#     cursor.execute("""
#         SELECT COUNT(*) as total_participants
#         FROM participants p
#         JOIN events e ON p.event_id = e.event_id
#         WHERE e.organizer_id = %s
#     """, (organizer_id,))
#     participants_result = cursor.fetchone()
#     participants = participants_result["total_participants"] if participants_result else 0

#     # CORRECTED QUERY: Get total unique volunteers involved in the organizer's events
#     cursor.execute("""
#         SELECT COUNT(DISTINCT vt.volunteer_id) as total_volunteers
#         FROM volunteer_tasks vt
#         JOIN events e ON vt.event_id = e.event_id
#         WHERE e.organizer_id = %s
#     """, (organizer_id,))
#     volunteers_result = cursor.fetchone()
#     volunteers = volunteers_result["total_volunteers"] if volunteers_result else 0

#     # CORRECTED QUERY: Get total unique volunteers with an 'assigned' status
#     cursor.execute("""
#         SELECT COUNT(DISTINCT vt.volunteer_id) as assigned_volunteers
#         FROM volunteer_tasks vt
#         JOIN events e ON vt.event_id = e.event_id
#         WHERE e.organizer_id = %s AND vt.status = 'assigned'
#     """, (organizer_id,))
#     assigned_result = cursor.fetchone()
#     assigned_volunteers = assigned_result["assigned_volunteers"] if assigned_result else 0

#     cursor.close()
#     db.close()

#     return jsonify({
#         "events": events,
#         "participants": participants,
#         "volunteers": volunteers,
#         "assigned_volunteers": assigned_volunteers
#     })@organizer_bp.route("/myevents")
# def myevents():
#     if "user_id" not in session:
#         return redirect(url_for("auth.login"))
    
#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)
#     cursor.execute("SELECT * FROM events WHERE organizer_id = %s", (session["user_id"],))
#     events = cursor.fetchall()
#     cursor.close()
#     conn.close()

#     return render_template("organizer/myevents.html", events=events)

# # @organizer_bp.route("/get_events")
# # def get_events():
# #     if "user_id" not in session:
# #         return jsonify({"events": []})

# #     conn = get_db_connection()
# #     cursor = conn.cursor(dictionary=True)
# #     cursor.execute("SELECT * FROM events WHERE organizer_id = %s", (session["user_id"],))
# #     events = cursor.fetchall()
# #     cursor.close()
# #     conn.close()

# #     for e in events:
# #         for key, value in e.items():
# #             if isinstance(value, timedelta):
# #                 e[key] = str(value)
# #             elif isinstance(value, (datetime, date)):
# #                 e[key] = value.isoformat()

# #     return jsonify({"events": events})
# @organizer_bp.route("/get_events")
# def get_events():
#     if "user_id" not in session:
#         return jsonify({"events": []})

#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)
    
#     cursor.execute("""
#         SELECT event_id AS id, 
#                title, 
#                description, 
#                event_date, 
#                event_time, 
#                location, 
#                category, 
#                tasks, 
#                status, 
#                volunteers_needed
#         FROM events
#         WHERE organizer_id = %s
#     """, (session["user_id"],))
    
#     events = cursor.fetchall()
#     cursor.close()
#     conn.close()

#     # Convert datetime / timedelta
#     for e in events:
#         for key, value in e.items():
#             if isinstance(value, timedelta):
#                 e[key] = str(value)
#             elif isinstance(value, (datetime, date)):
#                 e[key] = value.isoformat()

#     return jsonify({"events": events})

# @organizer_bp.route("/event/delete/<int:event_id>", methods=["POST"])
# def delete_event(event_id):
#     if "user_id" not in session:
#         return jsonify({"success": False, "message": "Not authenticated"})

#     conn = get_db_connection()
#     cursor = conn.cursor()
    
#     try:
#         cursor.execute("DELETE FROM events WHERE id = %s AND organizer_id = %s", 
#                       (event_id, session["user_id"]))
#         conn.commit()
#         success = cursor.rowcount > 0
#     except Exception as e:
#         success = False
#         print(f"Delete error: {e}")
#     finally:
#         cursor.close()
#         conn.close()
    
#     return jsonify({"success": success})

# # @organizer_bp.route("/event/view/<int:event_id>")
# # def view_event(event_id):
# #     if "user_id" not in session:
# #         return redirect(url_for("auth.login"))

# #     conn = get_db_connection()
# #     cursor = conn.cursor(dictionary=True)
    
# #     cursor.execute("""
# #         SELECT e.*, u.username as organizer_name 
# #         FROM events e 
# #         JOIN users u ON e.organizer_id = u.id 
# #         WHERE e.id = %s AND e.organizer_id = %s
# #     """, (event_id, session["user_id"]))
# #     event = cursor.fetchone()
    
# #     cursor.close()
# #     conn.close()

# #     if not event:
# #         return "Event not found or access denied", 404

# #     return render_template("organizer/view_event.html", event=event)
# @organizer_bp.route("/event/view/<int:event_id>")
# def view_event(event_id):
#     if "user_id" not in session:
#         return redirect(url_for("auth.login"))

#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)
    
#     cursor.execute("""
#     SELECT e.event_id AS id, 
#            e.title, 
#            e.description, 
#            e.event_date, 
#            e.event_time, 
#            e.location, 
#            e.category, 
#            e.tasks, 
#            e.status, 
#            e.volunteers_needed,
#            u.username AS organizer_name
#     FROM events e
#     JOIN users u ON e.organizer_id = u.id 
#     WHERE e.event_id = %s AND e.organizer_id = %s
# """, (event_id, session["user_id"]))
#    # ✅ event_id use cheyyali
#     event = cursor.fetchone()
    
#     cursor.close()
#     conn.close()

#     if not event:
#         return "Event not found or access denied", 404

#     return render_template("organizer/view_event.html", event=event)



# @organizer_bp.route("/event/edit/<int:event_id>", methods=["GET", "POST"])
# def edit_event(event_id):
#     if "user_id" not in session:
#         return redirect(url_for("auth.login"))

#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)

#     if request.method == "POST":
#         title = request.form["title"]
#         description = request.form["description"]
#         event_date = request.form["event_date"]
#         event_time = request.form["event_time"]
#         location = request.form["location"]
#         volunteers_needed = request.form["volunteers_needed"]
#         status = request.form["status"]

#         cursor.execute("""
#     UPDATE events 
#     SET title=%s, description=%s, event_date=%s, event_time=%s, 
#         location=%s, volunteers_needed=%s, status=%s 
#     WHERE event_id=%s AND organizer_id=%s
# """, (title, description, event_date, event_time, location, 
#       volunteers_needed, status, event_id, session["user_id"]))

#         conn.commit()
#         cursor.close()
#         conn.close()
        
#         return redirect(url_for("organizer.view_event", event_id=event_id))

#     cursor.execute("SELECT * FROM events WHERE id = %s AND organizer_id = %s", 
#                   (event_id, session["user_id"]))
#     event = cursor.fetchone()
    
#     cursor.close()
#     conn.close()

#     if not event:
#         return "Event not found or access denied", 404

#     return render_template("organizer/edit_event.html", event=event)
# # @organizer_bp.route("/get_volunteers_data")
# # def get_volunteers_data():
# #     if "user_id" not in session:
# #         return jsonify({"error": "Not logged in"}), 401

# #     organizer_id = session["user_id"]

# #     conn = get_db_connection()
# #     cursor = conn.cursor(dictionary=True)

# #     try:
# #         # Available volunteers (exclude assigned)
# #         cursor.execute("""
# #             SELECT volunteer_id, name, email, avatar, availability, skills, status, event_id, task
# #             FROM volunteers
# #             WHERE organizer_id = %s AND status IS NULL
# #         """, (organizer_id,))
# #         volunteers = cursor.fetchall()

# #         # All events
# #         cursor.execute("SELECT id, title, status FROM events WHERE organizer_id = %s", (organizer_id,))
# #         events = cursor.fetchall()

# #         # Assigned volunteers
# #         cursor.execute("""
# #             SELECT v.id, v.name, v.email, v.avatar, v.status, e.title as event, v.task
# #             FROM volunteers v
# #             JOIN events e ON v.event_id = e.id
# #             WHERE e.organizer_id = %s AND v.status IN ('assigned', 'confirmed')
# #         """, (organizer_id,))
# #         assigned_volunteers = cursor.fetchall()

# #     except Exception as e:
# #         print("Error fetching volunteers data:", e)
# #         return jsonify({"error": "Database error"}), 500

# #     finally:
# #         cursor.close()
# #         conn.close()

# #     return jsonify({
# #         "volunteers": volunteers,
# #         "events": events,
# #         "assigned_volunteers": assigned_volunteers
# #     })
# # @organizer_bp.route("/get_volunteers_data")
# # def get_volunteers_data():
# #     if "user_id" not in session:
# #         return jsonify({"error": "Not logged in"}), 401

# #     organizer_id = session["user_id"]

# #     conn = get_db_connection()
# #     cursor = conn.cursor(dictionary=True)

# #     try:
# #         # Available volunteers (not assigned to any event)
# #         cursor.execute("""
# #             SELECT volunteer_id, name, email, phone, availability, skills, status, event_id, hours_contributed
# #             FROM volunteers
# #             WHERE user_id = %s AND (status IS NULL OR status = 'pending')
# #         """, (organizer_id,))
# #         volunteers = cursor.fetchall()

# #         # All events by this organizer
# #         cursor.execute("""
# #             SELECT event_id, title, status
# #             FROM events
# #             WHERE organizer_id = %s
# #         """, (organizer_id,))
# #         events = cursor.fetchall()

# #         # Assigned volunteers
# #         cursor.execute("""
# #             SELECT v.volunteer_id, v.name, v.email, v.phone, v.status, e.title AS event, v.hours_contributed
# #             FROM volunteers v
# #             JOIN events e ON v.event_id = e.event_id
# #             WHERE e.organizer_id = %s AND v.status IN ('assigned', 'confirmed')
# #         """, (organizer_id,))
# #         assigned_volunteers = cursor.fetchall()

# #     except Exception as e:
# #         print("Error fetching volunteers data:", e)
# #         return jsonify({"error": "Database error"}), 500

# #     finally:
# #         cursor.close()
# #         conn.close()

# #     return jsonify({
# #         "volunteers": volunteers,
# #         "events": events,
# #         "assigned_volunteers": assigned_volunteers
# #     })
# @organizer_bp.route("/get_volunteers_data")
# def get_volunteers_data():
#     try:
#         conn = get_db_connection()
#         cursor = conn.cursor(dictionary=True)

#         # All volunteers
#         cursor.execute("""
#             SELECT volunteer_id AS id, name, email, skills, availability, status
#             FROM volunteers
#         """)
#         volunteers = cursor.fetchall()

#         # All upcoming/ongoing events
#         cursor.execute("""
#             SELECT event_id AS id, title, event_date, status
#             FROM events
#             WHERE status IN ('upcoming','ongoing')
#         """)
#         events = cursor.fetchall()

#         # Assigned volunteers (from volunteer_tasks)
#         cursor.execute("""
#             SELECT vt.task_id AS id, v.name, v.email, e.title AS event,
#                    vt.task_description AS task, vt.status
#             FROM volunteer_tasks vt
#             JOIN volunteers v ON vt.volunteer_id = v.volunteer_id
#             JOIN events e ON vt.event_id = e.event_id
#         """)
#         assigned_volunteers = cursor.fetchall()

#         cursor.close()
#         conn.close()

#         return jsonify({
#             "volunteers": volunteers,
#             "events": events,
#             "assigned_volunteers": assigned_volunteers
#         })
#     except Error as e:
#         return jsonify({"error": str(e)}), 500


# @organizer_bp.route("/assign_volunteer", methods=["POST"])
# def assign_volunteer():
#     try:
#         data = request.get_json()
#         volunteer_id = data.get("volunteer_id")
#         event_id = data.get("event_id")
#         task = data.get("task")

#         if not (volunteer_id and event_id and task):
#             return jsonify({"error": "Missing required fields"}), 400

#         conn = get_db_connection()
#         cursor = conn.cursor()

#         cursor.execute("""
#             INSERT INTO volunteer_tasks (event_id, volunteer_id, task_description, status, hours_contributed)
#             VALUES (%s, %s, %s, %s, %s)
#         """, (event_id, volunteer_id, task, "assigned", 0))

#         conn.commit()
#         cursor.close()
#         conn.close()

#         return jsonify({"success": "Volunteer assigned successfully!"})
#     except Error as e:
#         return jsonify({"error": str(e)}), 500
    
    
# # from flask import Blueprint, render_template, jsonify, request, session, redirect, url_for
# # from db import get_db_connection

# # organizer_bp = Blueprint("organizer", __name__, template_folder="templates")

# # -------------------------------------------------------------------
# # Participants Page (renders HTML)
# # -------------------------------------------------------------------
# @organizer_bp.route("/participants")
# def participants():
    

#     return render_template("organizer/participants.html")

# # -------------------------------------------------------------------
# # API Endpoint to fetch participants (AJAX)
# # -------------------------------------------------------------------
# @organizer_bp.route("/api/participants", endpoint="participants_data")
# def get_participants():
#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)
#     query = """
#         SELECT p.participant_id AS id,
#                p.name,
#                p.email,
#                e.title AS event,
#                DATE(p.registered_at) AS registrationDate,
#                'registered' AS status
#         FROM participants p
#         JOIN events e ON p.event_id = e.event_id
#         ORDER BY p.registered_at DESC
#     """
#     cursor.execute(query)
#     participants = cursor.fetchall()
#     cursor.close()
#     conn.close()
#     return jsonify(participants)




# # ONLY ONE LOGOUT ROUTE - REMOVE DUPLICATES
# @organizer_bp.route("/logout")
# def logout():
#     session.clear()
#     return redirect(url_for("auth.login"))
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
import random
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from mysql.connector import Error
from db import get_db_connection, close_db_connection
from datetime import timedelta, date, datetime
import math

organizer_bp = Blueprint("organizer", __name__, url_prefix="/organizer")

# -------------------------------------------------------------------
# Email Config
# -------------------------------------------------------------------
SENDER_EMAIL = "shakeerayarragudi@gmail.com"
SENDER_PASSWORD = "zdwc ykbo crzp ionh"


def send_verification_email(to_email, code):
    subject = "Your EventSphere Verification Code"
    body = f"Hello!\n\nYour verification code is: {code}\n\nUse this code to verify your email."

    msg = MIMEMultipart()
    msg["From"] = SENDER_EMAIL
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, to_email, msg.as_string())
        server.quit()
        print("✅ Email sent successfully!")
    except Exception as e:
        print("❌ Error sending email:", e)


# -------------------------------------------------------------------
# Organizer Signup + Verification
# -------------------------------------------------------------------
@organizer_bp.route('/becomeorganizer', methods=['GET'])
def becomeorganizer():
    return render_template(
        "organizer/organizer_form.html",
        full_name=session.get("organizer_full_name"),
        email=session.get("organizer_email")
    )


@organizer_bp.route("/become_organizer", methods=["POST", "GET"])
def become_organizer():
    if request.method == "POST":
        full_name = request.form.get("full_name")
        email = request.form.get("email")

        if not email:
            flash("Email is required", "danger")
            return render_template("organizer/organizer_form.html", full_name=full_name, email=email)

        verification_code = str(random.randint(100000, 999999))
        session["organizer_full_name"] = full_name
        session["organizer_email"] = email
        session["organizer_code"] = verification_code

        send_verification_email(email, verification_code)
        flash("📩 Verification code sent to your email address.", "success")
        return redirect(url_for("organizer.verify_email"))

    return redirect(url_for("organizer.becomeorganizer"))


@organizer_bp.route("/verify_email", methods=["GET", "POST"])
def verify_email():
    email = session.get("organizer_email")
    if not email:
        flash("Please fill out the organizer form first.", "warning")
        return redirect(url_for("organizer.become_organizer"))

    if request.method == "POST":
        entered_code = request.form.get("code")
        correct_code = session.get("organizer_code")

        if entered_code == correct_code:
            flash("✅ Email verified successfully! You are now an organizer.", "success")
            session.pop("organizer_code", None)
            session["is_organizer"] = True
            return redirect(url_for("organizer.dashboard"))
        else:
            flash("❌ Invalid verification code. Please try again.", "danger")

    return render_template("organizer/verify_organizer_email.html", email=email)


# -------------------------------------------------------------------
# Organizer Dashboard
# -------------------------------------------------------------------
@organizer_bp.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        flash("Please log in to access the organizer dashboard.", "warning")
        return redirect(url_for("auth.login"))

    if not session.get("is_organizer"):
        flash("You are not authorized to view the organizer dashboard.", "danger")
        return redirect(url_for("main.user_dashboard"))

    return render_template("organizer/dashboard.html", user=session.get("username"))


@organizer_bp.route("/dashboard_data")
def dashboard_data():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    organizer_id = session.get("user_id")
    if not organizer_id:
        return jsonify({"error": "Not logged in"}), 401

    # Get all events for the organizer
    cursor.execute("SELECT * FROM events WHERE organizer_id = %s", (organizer_id,))
    events = cursor.fetchall()

    # Format dates and times for JSON serialization
    for e in events:
        if "event_date" in e and e["event_date"]:
            e["event_date"] = e["event_date"].isoformat()
        if "event_time" in e and e["event_time"]:
            e["event_time"] = str(e["event_time"])
        if "created_at" in e and e["created_at"]:
            e["created_at"] = e["created_at"].isoformat()

    # Total participants
    cursor.execute("""
        SELECT COUNT(*) as total_participants
        FROM participants p
        JOIN events e ON p.event_id = e.event_id
        WHERE e.organizer_id = %s
    """, (organizer_id,))
    participants_result = cursor.fetchone()
    participants = participants_result["total_participants"] if participants_result else 0

    # Total unique volunteers
    cursor.execute("""
        SELECT COUNT(DISTINCT vt.volunteer_id) as total_volunteers
        FROM volunteer_tasks vt
        JOIN events e ON vt.event_id = e.event_id
        WHERE e.organizer_id = %s
    """, (organizer_id,))
    volunteers_result = cursor.fetchone()
    volunteers = volunteers_result["total_volunteers"] if volunteers_result else 0

    # Assigned volunteers
    cursor.execute("""
        SELECT COUNT(DISTINCT vt.volunteer_id) as assigned_volunteers
        FROM volunteer_tasks vt
        JOIN events e ON vt.event_id = e.event_id
        WHERE e.organizer_id = %s AND vt.status = 'assigned'
    """, (organizer_id,))
    assigned_result = cursor.fetchone()
    assigned_volunteers = assigned_result["assigned_volunteers"] if assigned_result else 0

    cursor.close()
    db.close()

    return jsonify({
        "events": events,
        "participants": participants,
        "volunteers": volunteers,
        "assigned_volunteers": assigned_volunteers
    })
#-------------------------------------------------------------------------------
# Add this import at the top of your file if you don't have it


# ... (your other routes like dashboard, dashboard_data, etc.)

@organizer_bp.route("/upcoming_events_paginated")
def upcoming_events_paginated():
    """
    Provides a paginated list of upcoming events for the organizer dashboard.
    """
    organizer_id = session.get("user_id")
    if not organizer_id:
        return jsonify({"error": "Not logged in"}), 401

    # Get the requested page number from the query string (e.g., ?page=2)
    page = request.args.get('page', 1, type=int)
    per_page = 5  # Number of events to show per page
    offset = (page - 1) * per_page

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    try:
        # First, get the total count of upcoming events for pagination controls
        cursor.execute("""
            SELECT COUNT(*) as total
            FROM events
            WHERE organizer_id = %s AND status = 'upcoming'
        """, (organizer_id,))
        total_events = cursor.fetchone()['total']
        total_pages = math.ceil(total_events / per_page)

        # Now, fetch only the events for the current page
        cursor.execute("""
            SELECT event_id, title, event_date, location, status
            FROM events
            WHERE organizer_id = %s AND status = 'upcoming'
            ORDER BY event_date ASC
            LIMIT %s OFFSET %s
        """, (organizer_id, per_page, offset))
        upcoming_events = cursor.fetchall()

        # Format dates for JSON
        for event in upcoming_events:
            if event.get("event_date"):
                event["event_date"] = event["event_date"].isoformat()

        return jsonify({
            "events": upcoming_events,
            "currentPage": page,
            "totalPages": total_pages
        })

    except Exception as e:
        print(f"Error fetching paginated events: {e}")
        return jsonify({"error": "Could not fetch event data"}), 500
    finally:
        cursor.close()
        db.close()

# -------------------------------------------------------------------
# Events
# -------------------------------------------------------------------
@organizer_bp.route("/myevents")
def myevents():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM events WHERE organizer_id = %s", (session["user_id"],))
    events = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template("organizer/myevents.html", events=events)


# @organizer_bp.route("/get_events")
# def get_events():
#     if "user_id" not in session:
#         return jsonify({"events": []})

#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)
    
#     cursor.execute("""
#         SELECT event_id AS id, 
#                title, 
#                description, 
#                event_date, 
#                event_time, 
#                location, 
#                category, 
#                tasks, 
#                status, 
#                volunteers_needed
#         FROM events
#         WHERE organizer_id = %s
#     """, (session["user_id"],))
    
#     events = cursor.fetchall()
# @organizer_bp.route("/get_events")
# def get_events():
#     organizer_id = session.get("user_id")
#     # ... (database connection)
#     cursor.execute("""
#         SELECT * FROM events 
#         WHERE organizer_id = %s 
#     """, (organizer_id,))
#     events = cursor.fetchall()
#     cursor.close()
#     conn.close()

#     for e in events:
#         for key, value in e.items():
#             if isinstance(value, timedelta):
#                 e[key] = str(value)
#             elif isinstance(value, (datetime, date)):
#                 e[key] = value.isoformat()

#     return jsonify({"events": events})
# from flask import jsonify, session
# from db_config import get_db_connection  # Make sure you import your database connection function
# from datetime import datetime, date, timedelta

# ... (your other blueprint code) ...

# @organizer_bp.route("/get_events")
# def get_events():
#     """
#     Fetches all events for the currently logged-in organizer.
#     This version includes events with a 'pending' status.
#     """
#     organizer_id = session.get("user_id")
#     if not organizer_id:
#         return jsonify({"error": "User not logged in"}), 401

#     conn = None
#     try:
#         conn = get_db_connection()
#         # Using dictionary=True to get results as dictionaries, which is easier for JSON
#         cursor = conn.cursor(dictionary=True) 

#         # --- FIX APPLIED HERE ---
#         # The "AND status != 'pending'" clause has been removed.
#         # This query now fetches ALL events for the organizer, regardless of status.
#         cursor.execute("""
#             SELECT * FROM events 
#             WHERE organizer_id = %s
#             ORDER BY created_at DESC
#         """, (organizer_id,))
        
#         events = cursor.fetchall()

#         # This loop is important to correctly format date/time objects for JSON
#         for event in events:
#             for key, value in event.items():
#                 if isinstance(value, timedelta):
#                     # Format timedelta to a string (e.g., HH:MM:SS)
#                     event[key] = str(value)
#                 elif isinstance(value, (datetime, date)):
#                     # Format date/datetime to a standard ISO string (e.g., "2025-09-22")
#                     event[key] = value.isoformat()
        
#         return jsonify({"events": events})

#     except Exception as e:
#         print(f"❌ DATABASE ERROR in get_events: {e}")
#         # Return an error message in JSON format
#         return jsonify({"error": "Could not fetch events from the database"}), 500

#     finally:
#         if conn and conn.is_connected():
#             cursor.close()
#             conn.close()
@organizer_bp.route("/get_events")
def get_events():
    """
    Fetches APPROVED events for the 'My Events' page.
    It deliberately excludes events with a 'pending' status.
    """
    organizer_id = session.get("user_id")
    if not organizer_id:
        return jsonify({"error": "User not logged in"}), 401

    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        # CORRECT QUERY: Selects all events that are NOT pending.
        cursor.execute("""
            SELECT * FROM events 
            WHERE organizer_id = %s AND status != 'pending'
            ORDER BY event_date DESC
        """, (organizer_id,))
        
        events = cursor.fetchall()

        # Format data for JSON
        for event in events:
            for key, value in event.items():
                if isinstance(value, (datetime, date, timedelta)):
                    event[key] = str(value)
        
        return jsonify({"events": events})

    except Exception as e:
        print(f"❌ DATABASE ERROR in get_events: {e}")
        return jsonify({"error": "Could not fetch events"}), 500

    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

# @organizer_bp.route("/create_event", methods=["GET", "POST"])
# def create_event():
#     if request.method == "POST":
#         title = request.form.get("eventTitle")
#         description = request.form.get("eventDescription")
#         event_date = request.form.get("eventDate")
#         event_time = request.form.get("eventTime")
#         location = request.form.get("eventLocation")
#         category = request.form.get("eventCategory")
#         tasks = request.form.get("eventTasks")
#         status = request.form.get("eventStatus")
#         volunteers = request.form.get("volunteerRequirement")
#         organizer_id = session.get("user_id")

#         conn = get_db_connection()
#         cursor = conn.cursor()
#         try:
#             cursor.execute("""
#                 INSERT INTO events 
#                 (title, description, event_date, event_time, location, category, tasks, status, volunteers_needed, organizer_id) 
#                 VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
#             """, (title, description, event_date, event_time, location, category, tasks, status, volunteers, organizer_id))

#             conn.commit()
#             event_id = cursor.lastrowid

#             if tasks:
#                 task_list = [t.strip() for t in tasks.split(",") if t.strip()]
#                 for task in task_list:
#                     cursor.execute("""
#                         INSERT INTO volunteer_tasks (event_id, task_description, status, hours_contributed)
#                         VALUES (%s, %s, %s, %s)
#                     """, (event_id, task, "assigned", 0))

#             conn.commit()
#             cursor.close()
#             conn.close()
#             return jsonify({"success": True})

#         except Exception as e:
#             conn.rollback()
#             cursor.close()
#             conn.close()
#             return jsonify({"success": False, "error": str(e)})

#     return render_template("organizer/create_event.html")
# @organizer_bp.route("/create_event", methods=["GET", "POST"])
# # @login_required # <-- Uncomment this if you have a login decorator
# def create_event():
#     """
#     Handles the creation of a new event proposal by an organizer.
#     - GET: Displays the event creation form.
#     - POST: Submits the event details to the database with a 'pending' status
#             for admin approval.
#     """
    
#     # --- Handle the form submission (POST request) ---
#     if request.method == "POST":
        
#         # 1. Check if the user is logged in by verifying session data
#         organizer_id = session.get("user_id")
#         if not organizer_id:
#             # If no user is logged in, return an authorization error
#             return jsonify({"success": False, "error": "Authorization failed. Please log in."}), 401

#         # 2. Get all the data from the submitted form
#         title = request.form.get("eventTitle")
#         description = request.form.get("eventDescription")
#         event_date = request.form.get("eventDate")
#         event_time = request.form.get("eventTime")
#         location = request.form.get("eventLocation")
#         volunteers = request.form.get("volunteerRequirement")
#         tasks = request.form.get("eventTasks", "") # Default to empty string if not provided
        
#         # 3. Enforce the 'pending' status for all new submissions
#         status = "pending"

#         # 4. Database insertion logic with robust error handling
#         conn = None
#         try:
#             conn = get_db_connection()
#             cursor = conn.cursor()

#             # The SQL INSERT statement. Using placeholders (%s) is crucial to prevent SQL injection.
#             sql_query = """
#                 INSERT INTO events 
#                 (title, description, event_date, event_time, location, tasks, status, volunteers_needed, organizer_id) 
#                 VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
#             """
            
#             # A tuple containing the data in the exact order of the columns in the query
#             event_data = (
#                 title, description, event_date, event_time, 
#                 location, tasks, status, volunteers, organizer_id
#             )

#             cursor.execute(sql_query, event_data)
            
#             # Commit the transaction to save the new event in the database
#             conn.commit()

#             # Return a success message in JSON format for the frontend
#             return jsonify({"success": True, "message": "Event proposal submitted for review."})

#         except Exception as e:
#             # If any database error occurs, roll back the changes
#             if conn:
#                 conn.rollback()
            
#             # Log the error for debugging and return a generic error message
#             print(f"❌ DATABASE ERROR in create_event: {e}")
#             return jsonify({
#                 "success": False, 
#                 "error": "A server error occurred while creating the event. Please try again later."
#             }), 500

#         finally:
#             # Ensure the database connection is always closed, even if errors occur
#             if conn and conn.is_connected():
#                 cursor.close()
#                 conn.close()

#     # --- Display the form (GET request) ---
#     # If the request method is not POST, it must be GET, so just show the page.
#     return render_template("organizer/create_event.html")
# In your organizer blueprint file (organizer.py)

@organizer_bp.route("/create_event", methods=["GET", "POST"])
def create_event():
    """
    Handles the creation of a new event proposal by an organizer.
    - This version correctly populates BOTH the `events` table
      AND the `volunteer_tasks` table.
    """
    
    if request.method == "POST":
        
        organizer_id = session.get("user_id")
        if not organizer_id:
            return jsonify({"success": False, "error": "Authorization failed. Please log in."}), 401

        # 1. Get all data from the form
        title = request.form.get("eventTitle")
        description = request.form.get("eventDescription")
        event_date = request.form.get("eventDate")
        event_time = request.form.get("eventTime")
        location = request.form.get("eventLocation")
        volunteers = request.form.get("volunteerRequirement")
        tasks_string = request.form.get("eventTasks", "") 
        category = request.form.get("eventCategory")
        status = "pending"

        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            # Step 1: Insert the main event into the 'events' table.
            # This stores the event details and the original task string for reference.
            sql_query = """
                INSERT INTO events 
                (title, description, event_date, event_time, location, tasks, status, 
                 volunteers_needed, organizer_id, category) 
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            event_data = (
                title, description, event_date, event_time, 
                location, tasks_string, status, volunteers, organizer_id, category
            )
            cursor.execute(sql_query, event_data)
            
            # Step 2: Get the unique ID of the event we just created.
            new_event_id = cursor.lastrowid

            # Step 3: If the organizer provided any tasks, process them.
            if tasks_string:
                # Step 4: Split the string (e.g., "setup, cleanup") into a list ['setup', 'cleanup'].
                task_list = [task.strip() for task in tasks_string.split(',') if task.strip()]
                
                # Step 5: Loop through the list and insert each task as a NEW ROW
                # into the `volunteer_tasks` table, linking it to the new event ID.
                for task_description in task_list:
                    cursor.execute("""
                        INSERT INTO volunteer_tasks (event_id, task_description, status)
                        VALUES (%s, %s, 'open')
                    """, (new_event_id, task_description))
            
            # Step 6: Commit the transaction to save everything to the database.
            conn.commit()

            return jsonify({"success": True, "message": "Event proposal submitted successfully."})

        except Exception as e:
            if conn:
                conn.rollback() # Undo changes if anything goes wrong
            print(f"❌ DATABASE ERROR in create_event: {e}")
            return jsonify({"success": False, "error": "A server error occurred."}), 500

        finally:
            if conn and conn.is_connected():
                cursor.close()
                conn.close()

    # For GET requests, just show the page.
    return render_template("organizer/create_event.html")


# @organizer_bp.route("/event/view/<int:event_id>")
# def view_event(event_id):
#     if "user_id" not in session:
#         return redirect(url_for("auth.login"))

#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)
    
#     cursor.execute("""
#         SELECT e.event_id AS id, 
#                e.title, 
#                e.description, 
#                e.event_date, 
#                e.event_time, 
#                e.location, 
#                e.category, 
#                e.tasks, 
#                e.status, 
#                e.volunteers_needed,
#                u.username AS organizer_name
#         FROM events e
#         JOIN users u ON e.organizer_id = u.id 
#         WHERE e.event_id = %s AND e.organizer_id = %s
#     """, (event_id, session["user_id"]))
    
#     event = cursor.fetchone()
#     cursor.close()
#     conn.close()

#     if not event:
#         return "Event not found or access denied", 404

#     return render_template("organizer/view_event.html", event=event)
@organizer_bp.route("/event/view/<int:event_id>")
def view_event(event_id):
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # --- FIX APPLIED HERE: Changed "e.event_id AS id" to just "e.event_id" ---
    cursor.execute("""
        SELECT e.event_id, 
               e.title, 
               e.description, 
               e.event_date, 
               e.event_time, 
               e.location, 
               e.category, 
               e.tasks, 
               e.status, 
               e.volunteers_needed,
               e.created_at,
               u.username AS organizer_name
        FROM events e
        JOIN users u ON e.organizer_id = u.id 
        WHERE e.event_id = %s AND e.organizer_id = %s
    """, (event_id, session["user_id"]))
    
    event = cursor.fetchone()
    cursor.close()
    conn.close()

    if not event:
        return "Event not found or access denied", 404

    return render_template("organizer/view_event.html", event=event)



# @organizer_bp.route("/event/edit/<int:event_id>", methods=["GET", "POST"])
# def edit_event(event_id):
#     if "user_id" not in session:
#         return redirect(url_for("auth.login"))

#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)

#     if request.method == "POST":
#         title = request.form["title"]
#         description = request.form["description"]
#         event_date = request.form["event_date"]
#         event_time = request.form["event_time"]
#         location = request.form["location"]
#         volunteers_needed = request.form["volunteers_needed"]
#         status = request.form["status"]

#         cursor.execute("""
#             UPDATE events 
#             SET title=%s, description=%s, event_date=%s, event_time=%s, 
#                 location=%s, volunteers_needed=%s, status=%s 
#             WHERE event_id=%s AND organizer_id=%s
#         """, (title, description, event_date, event_time, location, 
#               volunteers_needed, status, event_id, session["user_id"]))

#         conn.commit()
#         cursor.close()
#         conn.close()
        
#         return redirect(url_for("organizer.view_event", event_id=event_id))

#     cursor.execute("""
#     SELECT e.event_id AS id, 
#            e.title, 
#            e.description, 
#            e.event_date, 
#            e.event_time, 
#            e.location, 
#            e.category, 
#            e.tasks, 
#            e.status, 
#            e.volunteers_needed,
#            u.username AS organizer_name
#     FROM events e
#     JOIN users u ON e.organizer_id = u.id
#     WHERE e.event_id = %s AND e.organizer_id = %s
# """, (event_id, session["user_id"]))
#     event = cursor.fetchone()

#     cursor.close()
#     conn.close()

#     if not event:
#         return "Event not found or access denied", 404

#     return render_template("organizer/edit_event.html", event=event)
@organizer_bp.route("/event/edit/<int:event_id>", methods=["GET", "POST"])
def edit_event(event_id):
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":
        # Use .get() for safety. It won't crash if a field is missing.
        title = request.form.get("title")
        description = request.form.get("description")
        event_date = request.form.get("event_date")
        event_time = request.form.get("event_time")
        location = request.form.get("location")
        volunteers_needed = request.form.get("volunteers_needed")
        status = request.form.get("status")

        cursor.execute("""
            UPDATE events 
            SET title=%s, description=%s, event_date=%s, event_time=%s, 
                location=%s, volunteers_needed=%s, status=%s 
            WHERE event_id=%s AND organizer_id=%s
        """, (title, description, event_date, event_time, location, 
              volunteers_needed, status, event_id, session["user_id"]))

        conn.commit()
        cursor.close()
        conn.close()
        
        # Redirect to the 'My Events' page after a successful update
        return redirect(url_for("organizer.myevents"))

    # This part handles the GET request (showing the form)
    cursor.execute("""
        SELECT event_id, title, description, event_date, event_time, 
               location, category, tasks, status, volunteers_needed
        FROM events
        WHERE event_id = %s AND organizer_id = %s
    """, (event_id, session["user_id"]))
    event = cursor.fetchone()

    cursor.close()
    conn.close()

    if not event:
        return "Event not found or access denied", 404

    return render_template("organizer/edit_event.html", event=event)


@organizer_bp.route("/event/delete/<int:event_id>", methods=["POST"])
def delete_event(event_id):
    if "user_id" not in session:
        return jsonify({"success": False, "message": "Not authenticated"})

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        # 1. Delete from event_registrations first
        cursor.execute("DELETE FROM event_registrations WHERE event_id = %s", (event_id,))

        # 2. Delete from events table
        cursor.execute(
            "DELETE FROM events WHERE event_id = %s AND organizer_id = %s",
            (event_id, session["user_id"])
        )

        conn.commit()
        success = cursor.rowcount > 0

    except Exception as e:
        success = False
        print(f"Delete error: {e}")
    finally:
        cursor.close()
        conn.close()

    return jsonify({"success": success})


# -------------------------------------------------------------------
# Volunteers
# -------------------------------------------------------------------
# @organizer_bp.route("/volunteers")
# def volunteers():
#     return render_template("organizer/volunteers.html")


# @organizer_bp.route("/get_volunteers_data")
# def get_volunteers_data():
#     try:
#         conn = get_db_connection()
#         cursor = conn.cursor(dictionary=True)

#         # ✅ Volunteers (fixed)
#         cursor.execute("""
#             SELECT volunteer_id AS id, name, email, phone, skills, availability, hours_contributed
#             FROM volunteers
#         """)
#         volunteers = cursor.fetchall()

#         # ✅ Events (still correct)
#         cursor.execute("""
#             SELECT event_id AS id, title, event_date, status
#             FROM events
#             WHERE status IN ('upcoming','ongoing')
#         """)
#         events = cursor.fetchall()

#         # ✅ Assigned volunteers (from volunteer_tasks)
#         cursor.execute("""
#             SELECT vt.task_id AS id, v.name, v.email, e.title AS event,
#                    vt.task_description AS task, vt.status
#             FROM volunteer_tasks vt
#             JOIN volunteers v ON vt.volunteer_id = v.volunteer_id
#             JOIN events e ON vt.event_id = e.event_id
#         """)
#         assigned_volunteers = cursor.fetchall()

#         cursor.close()
#         conn.close()

#         return jsonify({
#             "volunteers": volunteers,
#             "events": events,
#             "assigned_volunteers": assigned_volunteers
#         })
#     except Exception as e:
#         print("❌ DB Error in get_volunteers_data:", e)
#         return jsonify({"error": str(e)}), 500


# @organizer_bp.route("/assign_volunteer", methods=["POST"])
# def assign_volunteer():
#     try:
#         data = request.get_json()
#         volunteer_id = data.get("volunteer_id")
#         event_id = data.get("event_id")
#         task = data.get("task")

#         if not (volunteer_id and event_id and task):
#             return jsonify({"error": "Missing required fields"}), 400

#         conn = get_db_connection()
#         cursor = conn.cursor()

#         cursor.execute("""
#             INSERT INTO volunteer_tasks (event_id, volunteer_id, task_description, status, hours_contributed)
#             VALUES (%s, %s, %s, %s, %s)
#         """, (event_id, volunteer_id, task, "assigned", 0))

#         conn.commit()
#         cursor.close()
#         conn.close()

#         return jsonify({"success": "Volunteer assigned successfully!"})
#     except Error as e:
#         return jsonify({"error": str(e)}), 500
# @organizer_bp.route("/volunteers")
# def volunteers():
#     return render_template("organizer/volunteers.html")



# @organizer_bp.route("/assign_volunteer", methods=["POST"])
# def assign_volunteer():
#     """
#     MODIFIED: Creates a new volunteer task and sets its status
#     directly to 'assigned'.
#     """
#     try:
#         data = request.get_json()
#         volunteer_id = data.get("volunteer_id")
#         event_id = data.get("event_id")
#         task = data.get("task")

#         if not all([volunteer_id, event_id, task]):
#             return jsonify({"error": "Missing required fields"}), 400

#         conn = get_db_connection()
#         cursor = conn.cursor()

#         # THE ONLY CHANGE IS HERE: 'pending' is now 'assigned'
#         cursor.execute("""
#             INSERT INTO volunteer_tasks (event_id, volunteer_id, task_description, status)
#             VALUES (%s, %s, %s, 'assigned')
#         """, (event_id, volunteer_id, task))
        
#         conn.commit()
#         cursor.close()
#         conn.close()

#         # You might want to change the success message to be more accurate
#         return jsonify({"success": "Volunteer has been assigned the task successfully!"})
#     except Error as e:
#         conn.rollback()
#         return jsonify({"error": f"Database error: {str(e)}"}), 500
#     # In organizer_bp.py

# @organizer_bp.route("/get_volunteers_data")
# def get_volunteers_data():
#     """
#     MODIFIED: Updated to work with the simplified 'assigned' status.
#     """
#     try:
#         conn = get_db_connection()
#         cursor = conn.cursor(dictionary=True)

#         # 1. Get volunteers who are ALREADY ASSIGNED to a task
#         cursor.execute("""
#             SELECT 
#                 vt.task_id, v.user_id AS volunteer_id, v.name, v.email, e.title AS event,
#                 vt.task_description AS task, vt.status
#             FROM volunteer_tasks vt
#             JOIN volunteers v ON vt.volunteer_id = v.user_id
#             JOIN events e ON vt.event_id = e.event_id
#             WHERE vt.status IN ('assigned', 'completed')
#         """)
#         assigned_volunteers = cursor.fetchall()

#         # Get the user IDs of volunteers who have an active task
#         busy_user_ids = {
#             v['volunteer_id'] for v in assigned_volunteers 
#             if v['status'] == 'assigned'  # A volunteer is only busy if their task is not yet completed
#         }

#         # 2. Get all volunteers
#         cursor.execute("SELECT user_id, name, email, skills, availability FROM volunteers")
#         all_volunteers = cursor.fetchall()
        
#         # Filter out the busy ones
#         available_volunteers = [
#             vol for vol in all_volunteers if vol['user_id'] not in busy_user_ids
#         ]
        
#         for vol in available_volunteers:
#             vol['id'] = vol.pop('user_id')

#         # 3. Get events for the dropdown
#         cursor.execute("SELECT event_id AS id, title, status FROM events WHERE status IN ('upcoming', 'ongoing')")
#         events = cursor.fetchall()

#         cursor.close()
#         conn.close()

#         return jsonify({
#             "available_volunteers": available_volunteers,
#             "assigned_volunteers": assigned_volunteers,
#             "events": events
#         })
#     except Exception as e:
#         print(f"DB Error in get_volunteers_data: {e}")
#         return jsonify({"error": str(e)}), 500
@organizer_bp.route("/volunteers")
def volunteers():
    return render_template("organizer/volunteers.html")



@organizer_bp.route("/assign_volunteer", methods=["POST"])
def assign_volunteer():
    # This function remains unchanged and is correct.
    try:
        data = request.get_json()
        volunteer_id = data.get("volunteer_id")
        event_id = data.get("event_id")
        task = data.get("task")

        if not all([volunteer_id, event_id, task]):
            return jsonify({"error": "Missing required fields"}), 400

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO volunteer_tasks (event_id, volunteer_id, task_description, status)
            VALUES (%s, %s, %s, 'assigned')
        """, (event_id, volunteer_id, task))
        
        conn.commit()
        cursor.close()
        conn.close()

        return jsonify({"success": "Volunteer has been assigned the task successfully!"})
    except Error as e:
        conn.rollback()
        return jsonify({"error": f"Database error: {str(e)}"}), 500

@organizer_bp.route("/get_volunteers_data")
def get_volunteers_data():
    """
    MODIFIED: Now handles pagination for the assigned volunteers list.
    """
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        # --- Pagination Setup ---
        page = request.args.get('page', 1, type=int)
        PER_PAGE = 5  # You can change this number to show more/less items per page
        offset = (page - 1) * PER_PAGE

        # --- Assigned Volunteers (Now Paginated) ---
        
        # 1a. First, get the TOTAL count of assigned volunteers for pagination logic
        cursor.execute("""
            SELECT COUNT(vt.task_id) AS total
            FROM volunteer_tasks vt
            JOIN volunteers v ON vt.volunteer_id = v.user_id
            WHERE vt.status IN ('assigned', 'completed')
        """)
        total_assigned = cursor.fetchone()['total']
        total_pages = math.ceil(total_assigned / PER_PAGE)

        # 1b. Now, get the specific page of assigned volunteers
        cursor.execute("""
            SELECT 
                vt.task_id, v.user_id AS volunteer_id, v.name, v.email, e.title AS event,
                vt.task_description AS task, vt.status
            FROM volunteer_tasks vt
            JOIN volunteers v ON vt.volunteer_id = v.user_id
            JOIN events e ON vt.event_id = e.event_id
            WHERE vt.status IN ('assigned', 'completed')
            ORDER BY vt.task_id DESC
            LIMIT %s OFFSET %s
        """, (PER_PAGE, offset))
        assigned_volunteers_items = cursor.fetchall()
        
        # --- Available Volunteers (No Pagination Needed) ---
        busy_user_ids = {
            v['volunteer_id'] for v in assigned_volunteers_items 
            if v['status'] == 'assigned'
        }

        cursor.execute("SELECT user_id, name, email, skills, availability FROM volunteers")
        all_volunteers = cursor.fetchall()
        
        available_volunteers = [
            vol for vol in all_volunteers if vol['user_id'] not in busy_user_ids
        ]
        
        for vol in available_volunteers:
            vol['id'] = vol.pop('user_id')

        # --- Events (No Pagination Needed) ---
        cursor.execute("SELECT event_id AS id, title, status FROM events WHERE status IN ('upcoming', 'ongoing')")
        events = cursor.fetchall()

        cursor.close()
        conn.close()

        # Structure the paginated data for the JSON response
        assigned_data = {
            "items": assigned_volunteers_items,
            "page": page,
            "per_page": PER_PAGE,
            "total": total_assigned,
            "total_pages": total_pages
        }

        return jsonify({
            "available_volunteers": available_volunteers,
            "assigned_volunteers": assigned_data, # Return the structured object
            "events": events
        })
    except Exception as e:
        print(f"DB Error in get_volunteers_data: {e}")
        return jsonify({"error": str(e)}), 500


# -------------------------------------------------------------------
# Participants
# -------------------------------------------------------------------
@organizer_bp.route("/participants")
def participants():
    return render_template("organizer/participants.html")


# @organizer_bp.route("/api/participants", endpoint="participants_data")
# def get_participants():
#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)
#     query = """
#         SELECT p.participant_id AS id,
#                p.name,
#                p.email,
#                e.title AS event,
#                DATE(p.registered_at) AS registrationDate,
#                'registered' AS status
#         FROM participants p
#         JOIN events e ON p.event_id = e.event_id
#         ORDER BY p.registered_at DESC
#     """
#     cursor.execute(query)
#     participants = cursor.fetchall()
#     cursor.close()
#     conn.close()
#     return jsonify(participants)
# In your EVENT/blueprints/organizer.py file

@organizer_bp.route("/api/participants", endpoint="participants_data")
def get_participants():
    # --- Step 1: Check if the organizer is logged in ---
    # We assume the organizer's ID is stored in session['user_id'] after they log in.
    # if 'user_id' not in session or session.get('role') != 'organizer':
    #     return jsonify({"error": "Unauthorized"}), 401
    
    organizer_id = session['user_id']

    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500

    cursor = conn.cursor(dictionary=True)
    try:
        # --- Step 2: The Corrected SQL Query ---
        # This query now filters for events created by the logged-in organizer.
        query = """
            SELECT p.participant_id AS id,
                   p.name,
                   p.email,
                   e.title AS event,
                   DATE_FORMAT(p.registered_at, '%%Y-%%m-%%d') AS registrationDate,
                   'registered' AS status
            FROM participants p
            JOIN events e ON p.event_id = e.event_id
            WHERE e.organizer_id = %s  -- <-- THIS IS THE CRITICAL FIX
            ORDER BY p.registered_at DESC
        """
        # Pass the organizer's ID as a parameter to the query
        cursor.execute(query, (organizer_id,))
        participants = cursor.fetchall()
        
        return jsonify(participants)

    except Exception as e:
        print(f"Database error in get_participants: {e}")
        return jsonify({"error": "An internal error occurred"}), 500
    finally:
        cursor.close()
        conn.close()


# -------------------------------------------------------------------
# Logout
# -------------------------------------------------------------------
@organizer_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
# In your organizer.py blueprint file

@organizer_bp.route("/requests")
 # Use your security decorator
def requests():
    """
    Renders the page that shows the organizer's own pending event requests.
    This is a read-only view.
    """
    return render_template("organizer/requests.html", user=session.get("username"))


# @organizer_bp.route("/api/pending-events")

# def get_pending_events():
#     """
#     API endpoint that returns a JSON list of the logged-in organizer's
#     events that have a 'pending' status.
#     """
#     conn = None
#     try:
#         conn = get_db_connection()
#         cursor = conn.cursor(dictionary=True)
#         organizer_id = session["user_id"]

#         cursor.execute(
#             "SELECT event_id, title, event_date, location FROM events WHERE organizer_id = %s AND status = 'pending'",
#             (organizer_id,)
#         )
#         events = cursor.fetchall()

#         # Format date objects to strings for clean JSON
#         for event in events:
#             if isinstance(event.get("event_date"), date):
#                 event["event_date"] = event["event_date"].strftime("%Y-%m-%d")

#         return jsonify({"events": events})

#     except Exception as e:
#         print(f"❌ Error in get_pending_events: {e}")
#         return jsonify({"error": "Failed to fetch pending events"}), 500
#     finally:
#         if conn and conn.is_connected():
#             cursor.close()
#             conn.close()
@organizer_bp.route("/get_pending_events")
def get_pending_events():
    """
    Fetches ONLY the pending events for the currently logged-in organizer.
    This route will serve the data for the "Requests" page.
    """
    organizer_id = session.get("user_id")
    if not organizer_id:
        return jsonify({"error": "User not logged in"}), 401

    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        # The query is changed to specifically select events with 'pending' status
        cursor.execute("""
            SELECT * FROM events 
            WHERE organizer_id = %s AND status = 'pending'
            ORDER BY created_at DESC
        """, (organizer_id,))
        
        events = cursor.fetchall()

        # Format date/time objects into strings for JSON compatibility
        for event in events:
            for key, value in event.items():
                if isinstance(value, timedelta):
                    event[key] = str(value)
                elif isinstance(value, (datetime, date)):
                    event[key] = value.isoformat()
        
        return jsonify({"events": events})

    except Exception as e:
        print(f"❌ DATABASE ERROR in get_pending_events: {e}")
        return jsonify({"error": "Could not fetch pending events"}), 500

    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

