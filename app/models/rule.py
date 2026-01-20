from extensions import db

class Rule(db.Model):
    __tablename__ = 'rules'

    id = db.Column(db.Integer, primary_key=True)
    illness_id = db.Column(db.Integer, db.ForeignKey('illnesses.id'), nullable=False)
    symptom_id = db.Column(db.Integer, db.ForeignKey('symptoms.id'), nullable=False)
    weight = db.Column(db.Float, nullable=False) # Weight between 0.1 and 1.0

    def __repr__(self):
        return f'<Rule Illness:{self.illness_id} Symptom:{self.symptom_id} Weight:{self.weight}>'
