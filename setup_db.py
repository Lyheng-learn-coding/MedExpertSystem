import pymysql
from app import create_app
from extensions import db
from app.models.user import User

def setup():
    # 1. Drop and Recreate database to ensure a clean state
    connection = pymysql.connect(host='localhost', user='root', password='')
    try:
        with connection.cursor() as cursor:
            cursor.execute("DROP DATABASE IF EXISTS expertsystem_database")
            cursor.execute("CREATE DATABASE expertsystem_database")
        print("Database 'expertsystem_database' has been reset.")
    finally:
        connection.close()

    # 2. Create tables and Admin user
    app = create_app()
    with app.app_context():
        print("Creating new tables...")
        db.create_all()
        
        # Create default admin
        admin = User(
            username='admin',
            email='admin@medexpert.com',
            full_name='Medical Admin',
            is_active=True,
            is_admin=True
        )
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print("Admin user created successfully!")
        print("Username: admin")
        print("Password: admin123")

if __name__ == "__main__":
    setup()