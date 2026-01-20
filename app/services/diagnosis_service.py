from app.models.illness import Illness
from app.models.rule import Rule
from app.models.diagnosis import Diagnosis
from extensions import db

class DiagnosisService:
    @staticmethod
    def calculate_diagnosis_for_illness(illness_id, selected_symptom_ids):
        from app.models.illness import Illness
        from app.models.rule import Rule
        
        illness = Illness.query.get(illness_id)
        if not illness: return None

        rules = Rule.query.filter_by(illness_id=illness.id).all()
        if not rules: return None

        total_weight = sum(rule.weight for rule in rules)
        matched_weight = sum(rule.weight for rule in rules if rule.symptom_id in selected_symptom_ids)

        score = (matched_weight / total_weight) if total_weight > 0 else 0
        
        risk = "Low"
        if score >= 0.8: risk = "High"
        elif score >= 0.4: risk = "Medium"

        return {
            'illness_id': illness.id,
            'illness_name_en': illness.name_en,
            'illness_name_kh': illness.name_kh,
            'score': round(score, 2),
            'risk_level': risk
        }

    @staticmethod
    def calculate_diagnosis(selected_symptom_ids):
        """
        Inference Engine:
        1. For each illness, find all rules associated with it.
        2. Calculate the total weight of all symptoms for that illness.
        3. Calculate the sum of weights for the symptoms selected by the user.
        4. final_score = (sum_selected_weights / total_illness_weights) (Scale 0-1)
        5. Return the diagnosis with the highest score.
        """
        all_illnesses = Illness.query.all()
        results = []

        for illness in all_illnesses:
            rules = Rule.query.filter_by(illness_id=illness.id).all()
            if not rules:
                continue

            total_illness_weight = sum(rule.weight for rule in rules)
            
            # Sum weights of symptoms that the user said YES to
            sum_selected_weights = sum(rule.weight for rule in rules if rule.symptom_id in selected_symptom_ids)

            if total_illness_weight > 0:
                final_score = (sum_selected_weights / total_illness_weight)
            else:
                final_score = 0

            risk_level = "Low"
            if final_score >= 0.8:
                risk_level = "High"
            elif final_score >= 0.4:
                risk_level = "Medium"

            results.append({
                'illness_id': illness.id,
                'illness_name_en': illness.name_en,
                'illness_name_kh': illness.name_kh,
                'score': round(final_score, 2),
                'risk_level': risk_level
            })

        # Sort by score descending and return the top result
        if results:
            best_match = max(results, key=lambda x: x['score'])
            # If the best match has a score of 0, it means no symptoms were matched for any illness
            if best_match['score'] == 0:
                return None
            return best_match
        
        return None

    @staticmethod
    def save_diagnosis(illness_id, score, risk_level, patient_name=None, patient_age=None, patient_gender=None, user_id=None):
        new_diagnosis = Diagnosis(
            illness_id=illness_id,
            score=score,
            risk_level=risk_level,
            patient_name=patient_name,
            patient_age=patient_age,
            patient_gender=patient_gender,
            user_id=user_id
        )
        db.session.add(new_diagnosis)
        db.session.commit()
        return new_diagnosis
