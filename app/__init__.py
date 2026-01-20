from flask import Flask, render_template
from config import Config
from extensions import db, login_manager, csrf

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize Extensions
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    login_manager.login_view = 'user.login'
    login_manager.login_message_category = 'info'

    # Register Blueprints
    from app.routes.user_routes import user_bp
    from app.routes.manage_routes import manage_bp
    from app.routes.diagnosis_routes import diagnosis_bp

    app.register_blueprint(user_bp)
    app.register_blueprint(manage_bp)
    app.register_blueprint(diagnosis_bp)

    # Global Dashboard Route
    @app.route('/')
    @app.route('/index')
    def index():
        from app.models.diagnosis import Diagnosis
        from app.models.symptom import Symptom
        from app.models.illness import Illness
        from flask_login import current_user
        
        if current_user.is_authenticated:
            if current_user.is_admin:
                # Admin sees everything
                stats = {
                    'total_diagnoses': Diagnosis.query.count(),
                    'high_risk': Diagnosis.query.filter_by(risk_level='High').count(),
                    'total_symptoms': Symptom.query.count(),
                    'total_illnesses': Illness.query.count()
                }
            else:
                # Regular user sees only their own data
                stats = {
                    'total_diagnoses': Diagnosis.query.filter_by(user_id=current_user.id).count(),
                    'high_risk': Diagnosis.query.filter_by(user_id=current_user.id, risk_level='High').count(),
                    'total_symptoms': Symptom.query.count(), # This is system-wide knowledge
                    'total_illnesses': Illness.query.count() # This is system-wide knowledge
                }
        else:
            # Guest sees zeros or global count (usually zeros or hidden)
            stats = {
                'total_diagnoses': 0,
                'high_risk': 0,
                'total_symptoms': Symptom.query.count(),
                'total_illnesses': Illness.query.count()
            }
        
        # --- Chart Data Calculation ---
        illnesses = Illness.query.all()
        # 1. Labels for Illnesses
        chart_labels = [ill.name_en for ill in illnesses]
        chart_counts = []
        
        # 2. Risk Distribution Counts
        risk_counts = [0, 0, 0] # [Low, Medium, High]

        if current_user.is_authenticated:
            # If Admin, count everything. If User, count only theirs.
            base_query = Diagnosis.query
            if not current_user.is_admin:
                base_query = base_query.filter_by(user_id=current_user.id)
            
            # Populate counts per illness
            for ill in illnesses:
                count = base_query.filter_by(illness_id=ill.id).count()
                chart_counts.append(count)
            
            # Populate counts per risk level
            risk_counts = [
                base_query.filter_by(risk_level='Low').count(),
                base_query.filter_by(risk_level='Medium').count(),
                base_query.filter_by(risk_level='High').count()
            ]
        else:
            chart_counts = [0] * len(illnesses)

        return render_template('index.html', 
                               stats=stats, 
                               illnesses=illnesses,
                               chart_labels=chart_labels,
                               chart_counts=chart_counts,
                               risk_counts=risk_counts)

    # Create Database Tables
    with app.app_context():
        db.create_all()

    return app
