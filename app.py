from flask import Flask, redirect, url_for
from config import Config
from controllers.auth_controller import auth_bp
from controllers.user_controller import users_bp

app = Flask(__name__, template_folder='views')
app.config.from_object(Config)

app.register_blueprint(auth_bp)
app.register_blueprint(users_bp, url_prefix='/usuarios')

@app.route('/')
def index():
    return redirect(url_for('auth.login'))

if __name__ == '__main__':
    app.run(debug=True)
