# MedExpert - Medical Expert System

A Rule-Based Medical Expert System built with Flask and MySQL for diagnostic assistance.

## 🚀 How to Set Up and Run

Follow these steps to get the project running on your local machine.

### 1. Clone the Project

```bash
git clone <your-repository-url>
cd ExpertSystem_project
```

### 2. Create and Activate Virtual Environment

This keeps the project libraries separate from your computer's global settings.

**On Windows:**

```bash
python -m venv venvUser
venv\Scripts\activate
python -m pip install --upgrade pip
```

### 3. Install Dependencies

Once your virtual environment is active, install all required libraries:

```bash
pip install -r requirements.txt
```

### 4. Database Setup

The app uses MySQL. Make sure your MySQL server is running (e.g., using XAMPP or MySQL Workbench).

**Option A: Using the SQL Dump (Manual)**

1. Open MySQL Workbench or phpMyAdmin.
2. Create a database named `expertsystem_database`.
3. Import the file located at `database/data_dump.sql`.

**Option B: Using Python Scripts (Automatic)**
You can also set up the database and initial data using the provided scripts:

```bash
python setup_db.py
python seed_data.py
```

### 5. Configuration

If your MySQL `root` user has a password, update the connection string in `config.py`:

```python
# Change this in config.py if you have a password
SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:YOUR_PASSWORD@localhost/expertsystem_database'
```

### 6. Run the Application

```bash
python run.py
```

The app will be available at: `http://127.0.0.1:5000`

---

## 🔑 Default Admin Credentials

- **Username:** `admin`
- **Password:** `admin123`

## 🛠 Tech Stack

- **Backend:** Flask (Python)
- **Database:** MySQL with SQLAlchemy ORM
- **Frontend:** HTML, Bootstrap (SB Admin 2), CSS/SCSS
- **Security:** CSRF Protection, Password Hashing
