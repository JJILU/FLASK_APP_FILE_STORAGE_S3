from flask import Flask
from extensions import db,migrate
from config import Config


def create_app():
    
    app = Flask(__name__, template_folder="templates")

    

    #  DB CONFIGURATIONS
    db_name = Config.DB_NAME
    db_username = Config.DB_USER
    db_password = Config.DB_PASSWORD 
    db_hostname = Config.DB_HOST 
    db_port = Config.DB_PORT

    # SQLite
    app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///boardinghouseuploads.sqlite3" 

    # PostgreSQL
    # app.config['SQLALCHEMY_DATABASE_URI'] = f'postgresql://{db_username}:{db_password}@{db_hostname}:{db_port}/{db_name}'


    # MySQL
    # app.config['SQLALCHEMY_DATABASE_URI'] = f'mysql+pymysql://{db_username}:{db_password}@{db_hostname}:{db_port}/{db_name}'

    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


    from models import Uploads

    # Initialize database
    db.init_app(app)
    migrate.init_app(app,db)

    # import and register blueprints
    from routes import user_bp

    app.register_blueprint(user_bp, url_prefix="/users")

   

    return app



