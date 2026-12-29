print("Starting database connection test")

from sqlalchemy import text
from config import app, db

with app.app_context():
    try:
        result = db.session.execute(
            text("SELECT DB_NAME() AS DatabaseName")
        )

        for row in result:
            print("Connected to database:", row.DatabaseName)

    except Exception as e:
        print("Database connection failed:", e)