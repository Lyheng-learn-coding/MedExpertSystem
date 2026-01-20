from extensions import db

class Illness(db.Model):
    __tablename__ = 'illnesses'

    id = db.Column(db.Integer, primary_key=True)
    name_en = db.Column(db.String(100), nullable=False)
    name_kh = db.Column(db.String(100), nullable=False)
    icon_class = db.Column(db.String(50), default='fas fa-notes-medical')

    # Relationship to rules
    rules = db.relationship('Rule', backref='illness', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Illness {self.name_en}>'
