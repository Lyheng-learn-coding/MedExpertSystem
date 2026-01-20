from extensions import db
from datetime import datetime

class Diagnosis(db.Model):
    __tablename__ = 'diagnose_history'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    patient_name = db.Column(db.String(100), nullable=True)
    patient_age = db.Column(db.Integer, nullable=True)
    patient_gender = db.Column(db.String(20), nullable=True)
    illness_id = db.Column(db.Integer, db.ForeignKey('illnesses.id'), nullable=False)
    score = db.Column(db.Float, nullable=False)
    risk_level = db.Column(db.String(20), nullable=False) # Low, Medium, High
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    illness = db.relationship('Illness', backref='diagnoses')
    user = db.relationship('User', backref='diagnoses')

    def __repr__(self):
        return f'<Diagnosis {self.risk_level} Score:{self.score}>'
