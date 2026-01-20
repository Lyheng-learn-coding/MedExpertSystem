from extensions import db

class Symptom(db.Model):
    __tablename__ = 'symptoms'

    id = db.Column(db.Integer, primary_key=True)
    symptom_en = db.Column(db.String(255), nullable=False)
    symptom_kh = db.Column(db.String(255), nullable=False)

    # Relationship to rules
    rules = db.relationship('Rule', backref='symptom', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Symptom {self.symptom_en}>'
