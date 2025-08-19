from flask import Flask
from .main import main as main_bp
from .admin import admin as admin_bp
from .posts import functions as posts_functions

def create_app():
    app = Flask(__name__)
    app.secret_key = 'secret'
    app.posts = posts_functions.read_csv()

    app.register_blueprint(main_bp)
    app.register_blueprint(admin_bp, url_prefix='/admin')

    try:
        arq = open("app/posts.csv", 'r')
        arq.close()
    except FileNotFoundError:
        arq = open("app/posts.csv", 'w')
        arq.write("TITLE,CONTENT\n")
        arq.close()

    return app