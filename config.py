import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key-medical-expert')
    
    # MySQL Database Configuration
    # Format: mysql+pymysql://user:password@host/dbname
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'mysql+pymysql://root:@localhost/expertsystem_database'
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False

