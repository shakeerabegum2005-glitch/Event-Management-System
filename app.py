# # # # from flask import Flask, redirect, url_for, session, flash, render_template
# # # # from datetime import timedelta # To set permanent session

# # # # # Import your blueprints
# # # # from blueprints.auth import auth_bp
# # # # from blueprints.main import main_bp 
# # # # from blueprints.admin import admin_bp

# # # # app = Flask(__name__)
# # # # app.secret_key = 'your_super_secret_and_long_key_here_replace_me_with_something_random' # !! IMPORTANT: Change this !!
# # # # app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(minutes=30) # Optional: Session timeout

# # # # # Register blueprints
# # # # app.register_blueprint(auth_bp, url_prefix='/auth')
# # # # app.register_blueprint(main_bp, url_prefix='/') # Or leave empty if main routes are at root

# # # # # --- Global Hooks or Error Handlers (Optional) ---
# # # # @app.before_request
# # # # def make_session_permanent():
# # # #     session.permanent = True

# # # # # Redirect root URL to login if not logged in, otherwise to main index
# # # # @app.route('/')
# # # # def index_redirect():
# # # #     if 'user_id' not in session:
# # # #         return redirect(url_for('auth.login'))
# # # #     return redirect(url_for('main.index'))

# # # # if __name__ == '__main__':
# # # #     app.run(debug=True)
# # # from flask import Flask, redirect, url_for, session, render_template
# # # from datetime import timedelta 

# # # # Import your blueprints
# # # from blueprints.auth import auth_bp
# # # from blueprints.main import main_bp 

# # # app = Flask(__name__)
# # # app.secret_key = 'your_super_secret_and_long_key_here_replace_me_with_something_random' 
# # # app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(minutes=30) 

# # # # Register blueprints
# # # app.register_blueprint(auth_bp, url_prefix='/auth')
# # # app.register_blueprint(main_bp, url_prefix='/') 

# # # @app.before_request
# # # def make_session_permanent():
# # #     session.permanent = True

# # # # Redirect root URL to login if not logged in, otherwise to main index
# # # @app.route('/')
# # # def index_redirect():
# # #     if 'user_id' not in session:
# # #         return redirect(url_for('auth.login'))
# # #     return redirect(url_for('main.index'))

# # # if __name__ == '__main__':
# # #     app.run(debug=True)
# # from flask import Flask, redirect, url_for, session, render_template
# # from datetime import timedelta # To set permanent session

# # # Import your blueprints
# # from blueprints.auth import auth_bp
# # from blueprints.main import main_bp 
# # from blueprints.admin import admin_bp
# # from blueprints.organizer import organizer_bp
# # from blueprints.volunteer import volunteer_bp

# # app = Flask(__name__)
# # app.secret_key = 'your_super_secret_and_long_key_here_replace_me_with_something_random' # !! IMPORTANT: Change this !!
# # app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(minutes=30) # Optional: Session timeout

# # # Register blueprints
# # app.register_blueprint(auth_bp, url_prefix='/auth')
# # app.register_blueprint(main_bp, url_prefix='/') 
# # app.register_blueprint(admin_bp, url_prefix='/admin')
# # app.register_blueprint(organizer_bp, url_prefix='/organizer')
# # app.register_blueprint(volunteer_bp, url_prefix='/volunteer')

# # # --- Global Hooks or Error Handlers (Optional) ---
# # @app.before_request
# # def make_session_permanent():
# #     session.permanent = True

# # # Redirect root URL to login if not logged in, otherwise to main index
# # @app.route('/')
# # def index_redirect():
# #     if 'user_id' not in session:
# #         return redirect(url_for('auth.login'))
    
# #     # After login, if user is admin, redirect to admin dashboard, else to user dashboard
# #     if session.get('email') == 'admin@site.com':
# #         return redirect(url_for('admin.admin_dashboard')) # Corrected: 'admin.admin_dashboard'
# #     return redirect(url_for('main.user_dashboard')) # Corrected: 'main.user_dashboard'

# # if __name__ == '__main__':
# #     app.run(debug=True)
# import os
# from flask import Flask, redirect, url_for, session, render_template
# from datetime import timedelta # To set permanent session

# # Import your blueprints
# from blueprints.auth import auth_bp
# from blueprints.main import main_bp 
# from blueprints.admin import admin_bp
# from blueprints.organizer import organizer_bp
# from blueprints.volunteer import volunteer_bp
# from blueprints.api import api_bp


# # from blueprints.participant import participant_bp
# from blueprints.participant import participant_bp
# # Base directory find cheyyi
# BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# # Flask app with templates folder path
# app = Flask(__name__, template_folder=os.path.join(BASE_DIR, "templates"), static_folder=os.path.join(BASE_DIR, "static"))

# app.secret_key = 'your_super_secret_and_long_key_here_replace_me_with_something_random'  # !! IMPORTANT: Change this !!
# app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(minutes=30) # Optional: Session timeout

# # Register blueprints
# app.register_blueprint(auth_bp, url_prefix='/auth')
# app.register_blueprint(main_bp, url_prefix='/') 
# app.register_blueprint(admin_bp, url_prefix='/admin')
# app.register_blueprint(organizer_bp, url_prefix='/organizer')
# app.register_blueprint(volunteer_bp, url_prefix='/volunteer')
# # app.register_blueprint(participant_bp, url_prefix='/participant')
# app.register_blueprint(participant_bp, url_prefix="/participant")
# app.register_blueprint(api_bp, url_prefix="/api")

# # --- Global Hooks or Error Handlers (Optional) ---
# @app.before_request
# def make_session_permanent():
#     session.permanent = True

# # Redirect root URL to login if not logged in, otherwise to main index
# @app.route('/')
# def index_redirect():
#     if 'user_id' not in session:
#         return redirect(url_for('auth.login'))
    
#     # After login, if user is admin, redirect to admin dashboard, else to user dashboard
#     if session.get('email') == 'admin@site.com':
#         return redirect(url_for('admin.admin_dashboard')) 
#     return redirect(url_for('main.user_dashboard')) 

# if __name__ == '__main__':
#     app.run(debug=True)
import os
from flask import Flask, redirect, url_for, session, render_template
from datetime import timedelta  # To set permanent session

# Import your blueprints
from blueprints.auth import auth_bp
from blueprints.main import main_bp 
from blueprints.admin import admin_bp
from blueprints.organizer import organizer_bp
from blueprints.volunteer import volunteer_bp
from blueprints.api import api_bp
from blueprints.participant import participant_bp

# Base directory
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Flask app with templates folder path
app = Flask(
    __name__, 
    template_folder=os.path.join(BASE_DIR, "templates"), 
    static_folder=os.path.join(BASE_DIR, "static")
)

# ✅ SECRET + SESSION SETTINGS (paste this right after app = Flask(...))
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret")  # fallback for dev
app.config.update(
    PERMANENT_SESSION_LIFETIME=timedelta(minutes=30),
    SESSION_COOKIE_SECURE=False,    # dev only, True in prod (HTTPS)
    SESSION_COOKIE_SAMESITE="Lax",  # "None" if cross-site cookies needed
)

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(main_bp, url_prefix='/') 
app.register_blueprint(admin_bp, url_prefix='/admin')
app.register_blueprint(organizer_bp, url_prefix='/organizer')
app.register_blueprint(volunteer_bp, url_prefix='/volunteer')
app.register_blueprint(participant_bp, url_prefix="/participant")
app.register_blueprint(api_bp, url_prefix="/api")

# --- Global Hooks or Error Handlers (Optional) ---
@app.before_request
def make_session_permanent():
    session.permanent = True

# Redirect root URL
@app.route('/')
def index_redirect():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    
    if session.get('email') == 'admin@site.com':
        return redirect(url_for('admin.admin_dashboard')) 
    return redirect(url_for('main.user_dashboard')) 

if __name__ == '__main__':
    app.run(debug=True)

