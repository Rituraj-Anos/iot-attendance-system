class Config:
    SECRET_KEY = "change_this_secret"  # Replace with a strong random value for real projects
    SQLALCHEMY_DATABASE_URI = "sqlite:///attendance.db"  # SQLite local database, safe for development
    SQLALCHEMY_TRACK_MODIFICATIONS = False               # Recommended setting to save memory
