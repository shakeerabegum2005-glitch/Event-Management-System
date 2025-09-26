from flask import Blueprint, request, jsonify, session
from db import get_db_connection
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import random

api_bp = Blueprint("api", __name__)

# ===================================================================
# USER MANAGEMENT ROUTES
# ===================================================================

@api_bp.route("/users", methods=["GET"])
def get_users():
    """
    Fetches ALL users (active and inactive) for the admin management page.
    """
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
        
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT id, CONCAT(first_name, ' ', last_name) AS name, email,
               created_at AS joined, status, role 
        FROM users ORDER BY created_at DESC;
    """
    try:
        cursor.execute(query)
        users_from_db = cursor.fetchall()
    except Exception as e:
        print(f"❌ DATABASE ERROR in get_users: {e}")
        return jsonify({"error": "An error occurred while fetching data."}), 500
    finally:
        cursor.close()
        conn.close()
    
    users_list = []
    for user in users_from_db:
        if user.get('joined'):
            user['joined'] = user['joined'].strftime("%b %d, %Y")
        user['avatar'] = f'https://randomuser.me/api/portraits/{"women" if random.random() > 0.5 else "men"}/{user["id"] % 100}.jpg'
        users_list.append(user)
        
    return jsonify(users_list)

@api_bp.route("/users", methods=["POST"])
def add_user():
    """Adds a new user to the database with a default 'active' status."""
    data = request.get_json()
    full_name = data.get("name", "").split(" ", 1)
    first_name = full_name[0]
    last_name = full_name[1] if len(full_name) > 1 else ''
    email = data.get("email")
    role_name = data.get("role")
    password = data.get("password")
    
    if not all([first_name, email, role_name, password]):
        return jsonify({"error": "Missing required fields."}), 400

    hashed_password = generate_password_hash(password)
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO users (first_name, last_name, username, email, password_hash, role, status) VALUES (%s, %s, %s, %s, %s, %s, 'active')",
            (first_name, last_name, email, email, hashed_password, role_name)
        )
        conn.commit()
    except Exception as e:
        conn.rollback()
        print(f"❌ DATABASE ERROR in add_user: {e}")
        return jsonify({"error": "Failed to add user. Email may already exist."}), 500
    finally:
        cursor.close()
        conn.close()
    return jsonify({"message": "User added successfully"}), 201

@api_bp.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    """Updates an existing user's information."""
    data = request.get_json()
    full_name = data.get("name", "").split(" ", 1)
    first_name = full_name[0]
    last_name = full_name[1] if len(full_name) > 1 else ''
    email = data.get("email")
    role_name = data.get("role")

    if not all([first_name, email, role_name]):
        return jsonify({"error": "Missing required fields."}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "UPDATE users SET first_name = %s, last_name = %s, email = %s, role = %s WHERE id = %s",
            (first_name, last_name, email, role_name, user_id)
        )
        conn.commit()
    except Exception as e:
        conn.rollback()
        print(f"❌ DATABASE ERROR in update_user: {e}")
        return jsonify({"error": "Failed to update user"}), 500
    finally:
        cursor.close()
        conn.close()
    return jsonify({"message": "User updated successfully"})

@api_bp.route("/users/<int:user_id>/deactivate", methods=["POST"])
def deactivate_user(user_id):
    """Sets a user's status to 'inactive' (soft delete)."""
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE users SET status = 'inactive' WHERE id = %s", (user_id,))
        conn.commit()
    except Exception as e:
        conn.rollback(); print(f"DB Error: {e}")
        return jsonify({"error": "Failed to deactivate user"}), 500
    finally:
        cursor.close(); conn.close()
    return jsonify({"message": "User deactivated successfully"})

@api_bp.route("/users/<int:user_id>/activate", methods=["POST"])
def activate_user(user_id):
    """Sets a user's status to 'active'."""
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE users SET status = 'active' WHERE id = %s", (user_id,))
        conn.commit()
    except Exception as e:
        conn.rollback(); print(f"DB Error: {e}")
        return jsonify({"error": "Failed to activate user"}), 500
    finally:
        cursor.close(); conn.close()
    return jsonify({"message": "User activated successfully"})

@api_bp.route("/users/<int:user_id>", methods=["DELETE"])
def permanent_delete_user(user_id):
    """Performs a PERMANENT delete of a user."""
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
        conn.commit()
        if cursor.rowcount == 0:
             return jsonify({"error": "User not found"}), 404
    except Exception as e:
        conn.rollback()
        print(f"DB Error on permanent delete: {e}")
        return jsonify({"error": "Cannot delete this user as they are linked to other records. Deactivate them instead."}), 409
    finally:
        cursor.close(); conn.close()
    return jsonify({"message": "User permanently deleted"})



@api_bp.route("/proposals", methods=["GET"])
def get_proposals():
    """
    Fetch pending/rejected proposals and upcoming/cancelled/completed events.
    """
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500

    cursor = conn.cursor(dictionary=True)
    query = """
        -- Part 1: Proposals (pending, rejected)
        SELECT
            p.proposal_id,
            p.event_name,
            p.event_date,
            p.status,
            p.proposed_date,
            CONCAT(u.first_name, ' ', u.last_name) AS proposed_by
        FROM event_proposals p
        JOIN users u ON p.proposed_by_user_id = u.id
        WHERE p.status IN ('pending', 'rejected')

        UNION ALL

        -- Part 2: Events (upcoming, cancelled, completed)
        SELECT
            e.event_id AS proposal_id,
            e.title AS event_name,
            CONCAT(e.event_date, ' ', e.event_time) AS event_date,
            e.status,
            e.created_at AS proposed_date,
            COALESCE(CONCAT(u.first_name, ' ', u.last_name), 'N/A') AS proposed_by
        FROM events e
        LEFT JOIN users u ON e.organizer_id = u.id
        WHERE e.status IN ('upcoming', 'cancelled', 'completed')

        ORDER BY proposed_date DESC;
    """
    try:
        cursor.execute(query)
        combined_list = cursor.fetchall()
    except Exception as e:
        print(f"❌ DATABASE ERROR in get_proposals: {e}")
        return jsonify({"error": "Failed to fetch list"}), 500
    finally:
        cursor.close()
        conn.close()

    # Format dates for frontend
    for item in combined_list:
        if item.get("proposed_date") and isinstance(item["proposed_date"], datetime):
            item["proposed_date"] = item["proposed_date"].strftime("%b %d, %Y")
        event_date_obj = item.get("event_date")
        if isinstance(event_date_obj, datetime):
            item["event_date"] = event_date_obj.strftime("%b %d, %Y, %I:%M %p")

    return jsonify(combined_list)




@api_bp.route("/proposals/<int:proposal_id>/status", methods=["PUT"])
def update_proposal_status(proposal_id):
    """
    Updates the status of a proposal to 'approved' or 'rejected'.
    If approved, it also creates a new event in the main 'events' table.
    """
    data = request.get_json()
    new_status = data.get("status")

    if new_status not in ['approved', 'rejected']:
        return jsonify({"error": "Invalid status value. Must be 'approved' or 'rejected'."}), 400

    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
        
    cursor = conn.cursor(dictionary=True)
    try:
        # Step 1: Update the status in the event_proposals table
        cursor.execute(
            "UPDATE event_proposals SET status = %s WHERE proposal_id = %s",
            (new_status, proposal_id)
        )

        # Step 2: If the proposal was approved, create a new event
        if new_status == 'approved':
            # Get the details of the proposal we just approved
            cursor.execute("SELECT * FROM event_proposals WHERE proposal_id = %s", (proposal_id,))
            proposal = cursor.fetchone()
            
            if proposal:
                print(f"✅ Proposal approved. Creating new event: {proposal['event_name']}")
                # Insert the approved proposal into the main events table
                cursor.execute(
                    """
                    INSERT INTO events (title, description, event_date, event_time, location, organizer_id, volunteers_needed, status) 
                    VALUES (%s, %s, DATE(%s), TIME(%s), %s, %s, %s, 'upcoming')
                    """,
                    (
                        proposal['event_name'], 
                        proposal['description'], 
                        proposal['event_date'], 
                        proposal['event_date'], 
                        proposal['location'], 
                        proposal['proposed_by_user_id'], 
                        10 # Default volunteers needed
                    )
                )
        
        conn.commit() # Save all changes to the database
    except Exception as e:
        conn.rollback() # Undo changes if an error occurs
        print(f"❌ DATABASE ERROR in update_proposal_status: {e}")
        return jsonify({"error": "Failed to update proposal status"}), 500
    finally:
        cursor.close()
        conn.close()

    return jsonify({"message": f"Proposal has been successfully {new_status}"})


# ===================================================================
# EVENT MONITORING ROUTES
# ===================================================================

# @api_bp.route("/events", methods=["GET"])
# def get_events():
#     """Fetches all approved events for the monitoring page."""
#     conn = get_db_connection()
#     if not conn:
#         return jsonify({"error": "Database connection failed"}), 500

#     cursor = conn.cursor(dictionary=True)
#     query = """
#         SELECT 
#             e.event_id, e.title AS event_name,
#             CONCAT(e.event_date, ' ', e.event_time) AS full_event_datetime,
#             e.location, e.status,
#             COALESCE(CONCAT(u.first_name, ' ', u.last_name), 'Not Assigned') AS organizer_name,
#             (SELECT COUNT(*) FROM participants p WHERE p.event_id = e.event_id) AS participant_count
#         FROM events e
#         LEFT JOIN users u ON e.organizer_id = u.id
#         ORDER BY e.event_date DESC, e.event_time DESC;
#     """
#     try:
#         cursor.execute(query)
#         events = cursor.fetchall()
#     except Exception as e:
#         print(f"❌ DATABASE ERROR in get_events: {e}")
#         return jsonify({"error": "Failed to fetch events"}), 500
#     finally:
#         cursor.close()
#         conn.close()

#     for event in events:
#         datetime_str = event.get('full_event_datetime')
#         if datetime_str:
#             try:
#                 datetime_obj = datetime.strptime(str(datetime_str), '%Y-%m-%d %H:%M:%S')
#                 event['event_date'] = datetime_obj.strftime("%a, %b %d, %Y - %I:%M %p")
#             except (ValueError, TypeError):
#                 event['event_date'] = str(datetime_str)
#         else:
#             event['event_date'] = 'Date/Time Not Set'
#         event.pop('full_event_datetime', None)

#     return jsonify(events)


# # ===================================================================
# # REPORTS ROUTE
# # ===================================================================

@api_bp.route("/reports/summary", methods=["GET"])
def get_reports_summary():
    """Gathers and calculates all data needed for the reports page."""
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
    
    cursor = conn.cursor(dictionary=True)
    summary_data = {}
    try:
        # User Role Distribution
        cursor.execute("SELECT role AS role_name, COUNT(id) AS count FROM users GROUP BY role")
        summary_data['user_roles'] = cursor.fetchall()

        # Event Status Breakdown
        cursor.execute("SELECT status, COUNT(event_id) AS count FROM events GROUP BY status")
        summary_data['event_statuses'] = cursor.fetchall()

        # Monthly Event Creation
        cursor.execute("""
            SELECT DATE_FORMAT(created_at, '%Y-%m') AS month, COUNT(event_id) AS count
            FROM events
            WHERE created_at >= DATE_SUB(NOW(), INTERVAL 6 MONTH)
            GROUP BY month ORDER BY month ASC;
        """)
        summary_data['monthly_events'] = cursor.fetchall()

        # Most Popular Events
        cursor.execute("""
            SELECT e.title, COUNT(p.participant_id) AS participant_count
            FROM events e
            LEFT JOIN participants p ON p.event_id = e.event_id
            GROUP BY e.event_id, e.title
            ORDER BY participant_count DESC LIMIT 5;
        """)
        summary_data['popular_events'] = cursor.fetchall()

    except Exception as e:
        print(f"❌ DATABASE ERROR in get_reports_summary: {e}")
        return jsonify({"error": "Failed to generate report data"}), 500
    finally:
        cursor.close()
        conn.close()
        
    return jsonify(summary_data)
@api_bp.route("/events", methods=["GET"])
def get_events():
    """Fetches all approved events for the monitoring page."""
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500

    cursor = conn.cursor(dictionary=True)
    
    # --- THIS IS THE CORRECTED QUERY THAT FIXES THE COUNT ---
    query = """
        SELECT 
            e.event_id, e.title AS event_name,
            CONCAT(e.event_date, ' ', e.event_time) AS full_event_datetime,
            e.location, e.status,
            COALESCE(CONCAT(u.first_name, ' ', u.last_name), 'Not Assigned') AS organizer_name,
            (SELECT COUNT(*) FROM registrations r WHERE r.event_id = e.event_id) AS participant_count
        FROM events e
        LEFT JOIN users u ON e.organizer_id = u.id
        ORDER BY e.event_date DESC, e.event_time DESC;
    """
    # --- END OF CORRECTION ---
    
    try:
        cursor.execute(query)
        events = cursor.fetchall()
    except Exception as e:
        print(f"❌ DATABASE ERROR in get_events: {e}")
        return jsonify({"error": "Failed to fetch events"}), 500
    finally:
        cursor.close()
        conn.close()

    for event in events:
        datetime_str = event.get('full_event_datetime')
        if datetime_str:
            try:
                datetime_obj = datetime.strptime(str(datetime_str), '%Y-%m-%d %H:%M:%S')
                event['event_date'] = datetime_obj.strftime("%a, %b %d, %Y - %I:%M %p")
            except (ValueError, TypeError):
                event['event_date'] = str(datetime_str)
        else:
            event['event_date'] = 'Date/Time Not Set'
        event.pop('full_event_datetime', None)

    return jsonify(events)

# ===================================================================
# SETTINGS & PROFILE ROUTES
# ===================================================================

@api_bp.route("/profile", methods=["GET"])
def get_profile():
    """Fetches profile data for the currently logged-in admin."""
    if 'user_id' not in session:
        return jsonify({"error": "User not logged in"}), 401

    user_id = session['user_id']
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT first_name, last_name, email FROM users WHERE id = %s", (user_id,))
        user = cursor.fetchone()
        if not user:
            return jsonify({"error": "User not found"}), 404
    except Exception as e:
        print(f"❌ DATABASE ERROR in get_profile: {e}")
        return jsonify({"error": "Failed to retrieve profile"}), 500
    finally:
        cursor.close()
        conn.close()

    return jsonify(user)

@api_bp.route("/profile", methods=["PUT"])
def update_profile():
    """Updates the profile data for the currently logged-in admin."""
    if 'user_id' not in session:
        return jsonify({"error": "User not logged in"}), 401

    user_id = session['user_id']
    data = request.get_json()
    first_name = data.get("firstName")
    last_name = data.get("lastName")
    email = data.get("email")

    if not all([first_name, last_name, email]):
        return jsonify({"error": "Missing required fields"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "UPDATE users SET first_name = %s, last_name = %s, email = %s WHERE id = %s",
            (first_name, last_name, email, user_id)
        )
        conn.commit()
        session['username'] = f"{first_name} {last_name}"
    except Exception as e:
        conn.rollback()
        print(f"❌ DATABASE ERROR in update_profile: {e}")
        return jsonify({"error": "Failed to update profile. Email may be in use."}), 500
    finally:
        cursor.close()
        conn.close()

    return jsonify({"message": "Profile updated successfully"})

@api_bp.route("/profile/password", methods=["PUT"])
def update_password():
    """Updates the password for the currently logged-in admin."""
    if 'user_id' not in session:
        return jsonify({"error": "User not logged in"}), 401

    user_id = session['user_id']
    data = request.get_json()
    current_password = data.get("currentPassword")
    new_password = data.get("newPassword")
    confirm_password = data.get("confirmPassword")

    if not all([current_password, new_password, confirm_password]):
        return jsonify({"error": "All password fields are required"}), 400
    
    if new_password != confirm_password:
        return jsonify({"error": "New passwords do not match"}), 400

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT password_hash FROM users WHERE id = %s", (user_id,))
        user = cursor.fetchone()
        if not user:
            return jsonify({"error": "User not found"}), 404
        
        if not check_password_hash(user['password_hash'], current_password):
            return jsonify({"error": "Current password is incorrect"}), 403

        new_password_hash = generate_password_hash(new_password)
        cursor.execute( "UPDATE users SET password_hash = %s WHERE id = %s", (new_password_hash, user_id))
        conn.commit()
    except Exception as e:
        conn.rollback()
        print(f"❌ DATABASE ERROR in update_password: {e}")
        return jsonify({"error": "Failed to update password"}), 500
    finally:
        cursor.close()
        conn.close()

    return jsonify({"message": "Password updated successfully"})
# In api.py, REPLACE your existing create_proposal function with this one.

@api_bp.route("/proposals", methods=["POST"])
def create_proposal():
    """
    Allows a logged-in user (organizer) to submit a new event proposal
    AND creates a notification for all admins.
    """
    if 'user_id' not in session:
        return jsonify({"error": "Authentication required to create a proposal."}), 401

    data = request.get_json()
    organizer_id = session['user_id']
    
    event_name = data.get("eventName")
    event_date = data.get("eventDate")
    location = data.get("location")
    description = data.get("description")

    if not all([event_name, event_date, location, description]):
        return jsonify({"error": "Missing required fields."}), 400

    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500

    # Use a dictionary cursor to easily read data
    cursor = conn.cursor(dictionary=True)
    try:
        # Step 1: Insert the new proposal
        cursor.execute(
            """
            INSERT INTO event_proposals (event_name, description, event_date, location, proposed_by_user_id, status)
            VALUES (%s, %s, %s, %s, %s, 'pending')
            """,
            (event_name, description, event_date, location, organizer_id)
        )

        # --- NOTIFICATION LOGIC FOR ADMINS ---
        # Step 2: Get the name of the organizer who submitted the proposal
        cursor.execute("SELECT first_name, last_name FROM users WHERE id = %s", (organizer_id,))
        organizer = cursor.fetchone()
        organizer_name = f"{organizer['first_name']} {organizer['last_name']}" if organizer else "An organizer"
        
        # Step 3: Find all admin users
        cursor.execute("SELECT id FROM users WHERE role = 'admin'")
        admins = cursor.fetchall()
        
        # Step 4: Create a notification for each admin
        if admins:
            notification_message = f"New event proposal '{event_name}' from {organizer_name} requires your approval."
            for admin in admins:
                cursor.execute(
                    "INSERT INTO notifications (user_id, message) VALUES (%s, %s)",
                    (admin['id'], notification_message)
                )
        # --- END OF NOTIFICATION LOGIC ---
        
        conn.commit()
        return jsonify({"message": "Event proposal submitted successfully!"}), 201

    except Exception as e:
        conn.rollback()
        print(f"❌ DATABASE ERROR in create_proposal: {e}")
        return jsonify({"error": "Failed to submit proposal."}), 500
    finally:
        cursor.close()
        conn.close()
#----------------------------------------------------------------------
# @api_bp.route("/pending-proposals", methods=["GET"])
def get_pending_proposals():
    """
    Fetch only the pending event proposals from the 'events' table.
    """
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500

    cursor = conn.cursor(dictionary=True)

    # We query the 'events' table directly for 'pending' status
    query = """
        SELECT
            e.event_id,
            e.title AS event_name,
            CONCAT(e.event_date, ' ', e.event_time) AS event_date,
            e.status,
            e.created_at AS proposed_date,
            COALESCE(CONCAT(u.first_name, ' ', u.last_name), 'Unknown') AS proposed_by
        FROM events e
        LEFT JOIN users u ON e.organizer_id = u.id
        WHERE e.status = 'pending'
        ORDER BY e.created_at DESC;
    """

    try:
        cursor.execute(query)
        proposals = cursor.fetchall()
    except Exception as e:
        print(f"❌ DATABASE ERROR in get_pending_proposals: {e}")
        return jsonify({"error": "Failed to fetch list"}), 500
    finally:
        cursor.close()
        conn.close()

    # Format dates for frontend
    for item in proposals:
        if item.get("proposed_date") and isinstance(item["proposed_date"], datetime):
            item["proposed_date"] = item["proposed_date"].strftime("%b %d, %Y")
        
        # Format event_date (which is now "Date Time")
        if item.get("event_date"):
             # Since it's a string from SQL CONCAT, we might need to parse it or just pass it.
             # Let's pass it as is for now, your frontend handles it.
             pass

    return jsonify(proposals)   
@api_bp.route("/proposals/<int:event_id>/status", methods=["PUT"])
def update_event_status(event_id):
    """
    Updates the status of an event in the 'events' table.
    """
    data = request.get_json()
    action = data.get("status")  # "approved" or "rejected"

    if action not in ['approved', 'rejected']:
        return jsonify({"error": "Invalid action."}), 400

    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
        
    cursor = conn.cursor(dictionary=True)
    try:
        # 1. Get event details for notification
        cursor.execute("SELECT title, organizer_id FROM events WHERE event_id = %s", (event_id,))
        event = cursor.fetchone()

        if not event:
            return jsonify({"error": "Event not found"}), 404

        organizer_id = event['organizer_id']
        event_title = event['title']

        # 2. Perform the action
        if action == 'approved':
            # Update status from 'pending' to 'upcoming'
            cursor.execute(
                "UPDATE events SET status = 'upcoming' WHERE event_id = %s",
                (event_id,)
            )
            message = f"Your event proposal '{event_title}' has been approved!"
            
        elif action == 'rejected':
            # Delete the rejected event proposal
            cursor.execute("DELETE FROM events WHERE event_id = %s", (event_id,))
            message = f"Your event proposal '{event_title}' was not approved."

        # 3. Create Notification for the Organizer
        if organizer_id:
            create_notification(organizer_id, message, event_id)

        conn.commit()
        return jsonify({"message": f"Event has been {action}."})

    except Exception as e:
        conn.rollback()
        print(f"❌ DATABASE ERROR in update_event_status: {e}")
        return jsonify({"error": "Failed to update status"}), 500
    finally:
        cursor.close()
        conn.close()     