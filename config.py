import os
import pathlib
import connexion
from urllib.parse import quote_plus
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from dotenv import load_dotenv

#Get project directory
basedir = pathlib.Path(__file__).parent.resolve()
load_dotenv(basedir / ".env")

#Create Connexion application
connex_app = connexion.App(
    __name__,
    specification_dir=str(basedir)
)

#Get Flask application
app = connex_app.app

server = os.environ.get("DB_SERVER")
database = os.environ.get("DB_NAME")
username = os.environ.get("DB_USER")
password = os.environ.get("DB_PASSWORD")

#Error message is any database settings are missing
if not all([server, database, username, password]):
    raise RuntimeError(
        "Missing database variables"
    )

connection_string = (
    "DRIVER={ODBC Driver 17 for SQL SERVER};"
    f"SERVER={server};"
    f"DATABASE={database};"
    f"UID={username};"
    f"PWD={password};"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;"
)

app.config["SQLALCHEMY_DATABASE_URI"] = (
    "mssql+pyodbc:///?odbc_connect="
    + quote_plus(connection_string)
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
ma = Marshmallow(app)