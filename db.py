import mysql.connector
from mysql.connector import errorcode
from flask import g, current_app # Import g and current_app for Flask app context

def get_db_connection():
    """Establishes and returns a new database connection for the current request context."""
    if 'db' not in g:
        try:
            g.db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="shakeera22", # !! Ensure this is correct !!
                database="eventsphere"
            )
        except mysql.connector.Error as err:
            if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
                print("Error: Something is wrong with your MySQL user name or password.")
            elif err.errno == errorcode.ER_BAD_DB_ERROR:
                print("Error: The database 'eventsphere' does not exist.")
            else:
                print(f"Error connecting to database: {err}")
            g.db = None # Set db to None if connection fails
    return g.db

def close_db_connection(e=None):
    """Closes the database connection at the end of the request context."""
    db = g.pop('db', None) # Get the connection from g and remove it
    if db is not None and db.is_connected():
        db.close()
        # print("Database connection closed.") # Optional: for debugging

def init_app(app):
    """Initializes the Flask app with database teardown.
    This function should be called once when the Flask app starts.
    """
    app.teardown_appcontext(close_db_connection)
    # You can add other initialization here if needed,
    # e.g., creating tables if they don't exist (though often done via migrations or external scripts)
    # Example:
    # with app.app_context():
    #     conn = get_db_connection()
    #     if conn:
    #         cursor = conn.cursor()
    #         try:
    #             # You might read schema.sql and execute it here for initial setup
    #             # For MySQL, you often need to split statements
    #             # For this project, assume schema is set up externally for now.
    #             pass
    #         except mysql.connector.Error as err:
    #             print(f"Error initializing database schema: {err}")
    #         finally:
    #             if cursor: cursor.close()
    #             # Connection will be closed by teardown_appcontext