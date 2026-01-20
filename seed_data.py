from app import create_app
from extensions import db
from app.models.illness import Illness
from app.models.symptom import Symptom
from app.models.rule import Rule

def seed():
    app = create_app()
    with app.app_context():
        print("Seeding database with initial medical data...")
        
        # 1. Add Illnesses
        illnesses_data = [
            ('Hypertension', 'លើសឈាម'),
            ('Throat Problems', 'បញ្ហាបំពង់ក'),
            ('Low Vision', 'ការមើលឃើញចុះខ្សោយ'),
            ('Tooth Problems', 'បញ្ហាធ្មេញ'),
            ('Acute Abdominal Pain', 'ឈឺពោះស្រួចស្រាវ')
        ]
        
        illness_objs = {}
        for en, kh in illnesses_data:
            ill = Illness.query.filter_by(name_en=en).first()
            if not ill:
                ill = Illness(name_en=en, name_kh=kh)
                db.session.add(ill)
                db.session.flush() # Get ID
            illness_objs[en] = ill

        # 2. Add Symptoms
        symptoms_data = [
            ('Do you have a persistent headache?', 'តើអ្នកមានអាការៈឈឺក្បាលជាប់រហូតមែនទេ?'),
            ('Do you feel dizzy or lightheaded?', 'តើអ្នកមានអារម្មណ៍ថាវិលមុខមែនទេ?'),
            ('Do you have a sore throat?', 'តើអ្នកមានអាការៈឈឺបំពង់កមែនទេ?'),
            ('Is it painful to swallow?', 'តើអ្នកមានការឈឺចាប់នៅពេលលេបទឹកមាត់មែនទេ?'),
            ('Is your vision blurry?', 'តើការមើលឃើញរបស់អ្នកស្រពិចស្រពិលមែនទេ?'),
            ('Do you have sensitivity to light?', 'តើភ្នែករបស់អ្នកចាញ់ពន្លឺមែនទេ?'),
            ('Do you have sharp tooth pain?', 'តើអ្នកមានការឈឺធ្មេញខ្លាំងមែនទេ?'),
            ('Do your gums bleed?', 'តើអញ្ចាញធ្មេញរបស់អ្នកមានហូរឈាមមែនទេ?'),
            ('Do you have sharp pain in your stomach?', 'តើអ្នកមានការឈឺចាប់ខ្លាំងនៅក្នុងពោះមែនទេ?'),
            ('Is your stomach bloated?', 'តើអ្នកមានអាការៈហើមពោះមែនទេ?')
        ]
        
        symptom_objs = []
        for en, kh in symptoms_data:
            sym = Symptom.query.filter_by(symptom_en=en).first()
            if not sym:
                sym = Symptom(symptom_en=en, symptom_kh=kh)
                db.session.add(sym)
                db.session.flush()
            symptom_objs.append(sym)

        # 3. Add Rules (Mapping Symptoms to Illnesses with Weights)
        # Mapping: (Illness Name, Symptom Index in symptoms_data, Weight)
        rules_map = [
            ('Hypertension', 0, 0.8), ('Hypertension', 1, 0.7),
            ('Throat Problems', 2, 0.9), ('Throat Problems', 3, 0.8),
            ('Low Vision', 4, 0.9), ('Low Vision', 5, 0.7),
            ('Tooth Problems', 6, 0.9), ('Tooth Problems', 7, 0.6),
            ('Acute Abdominal Pain', 8, 0.9), ('Acute Abdominal Pain', 9, 0.7)
        ]

        for ill_name, sym_idx, weight in rules_map:
            ill = illness_objs[ill_name]
            sym = symptom_objs[sym_idx]
            # Check if rule exists
            rule = Rule.query.filter_by(illness_id=ill.id, symptom_id=sym.id).first()
            if not rule:
                rule = Rule(illness_id=ill.id, symptom_id=sym.id, weight=weight)
                db.session.add(rule)

        db.session.commit()
        print("Successfully seeded 5 Illnesses, 10 Symptoms, and 10 Rules!")

if __name__ == "__main__":
    seed()
