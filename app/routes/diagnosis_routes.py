from flask import Blueprint, render_template, request, jsonify, flash, redirect, url_for
from app.models.symptom import Symptom
from app.services.diagnosis_service import DiagnosisService
from flask_login import login_required

diagnosis_bp = Blueprint('diagnosis', __name__)

@diagnosis_bp.route('/diagnose', defaults={'category_id': None}, methods=['GET', 'POST'])
@diagnosis_bp.route('/diagnose/<int:category_id>', methods=['GET', 'POST'])
@login_required
def diagnose(category_id):
    from app.models.illness import Illness
    from app.models.rule import Rule
    from flask_login import current_user
    
    illness = None
    if category_id:
        illness = Illness.query.get_or_404(category_id)
    
    if request.method == 'POST':
        selected_symptoms = request.form.getlist('symptoms')
        selected_symptoms = [int(id) for id in selected_symptoms]
        patient_name = request.form.get('patient_name', 'Anonymous')
        patient_age = request.form.get('patient_age')
        patient_gender = request.form.get('patient_gender')
        
        if category_id:
            result = DiagnosisService.calculate_diagnosis_for_illness(category_id, selected_symptoms)
        else:
            result = DiagnosisService.calculate_diagnosis(selected_symptoms)
        
        if result:
            DiagnosisService.save_diagnosis(
                result['illness_id'], 
                result['score'], 
                result['risk_level'],
                patient_name=patient_name,
                patient_age=patient_age,
                patient_gender=patient_gender,
                user_id=current_user.id
            )
        
        return render_template('result.html', result=result, patient_name=patient_name, patient_age=patient_age, patient_gender=patient_gender)

    # If a category is selected, show only those symptoms. Otherwise show all.
    if category_id:
        rules = Rule.query.filter_by(illness_id=category_id).all()
        symptoms = [rule.symptom for rule in rules]
    else:
        from app.models.symptom import Symptom
        symptoms = Symptom.query.all()
    
    return render_template('diagnose.html', symptoms=symptoms, illness=illness)

@diagnosis_bp.route('/history')
@login_required
def history():
    from app.models.diagnosis import Diagnosis
    from flask_login import current_user
    
    if current_user.is_admin:
        diagnoses = Diagnosis.query.order_by(Diagnosis.created_at.desc()).all()
    else:
        diagnoses = Diagnosis.query.filter_by(user_id=current_user.id).order_by(Diagnosis.created_at.desc()).all()
        
    return render_template('history.html', diagnoses=diagnoses)

@diagnosis_bp.route('/diagnosis/delete/<int:id>')
@login_required
def delete_diagnosis(id):
    from app.models.diagnosis import Diagnosis
    from extensions import db
    diagnosis = Diagnosis.query.get_or_404(id)
    db.session.delete(diagnosis)
    db.session.commit()
    flash('Diagnosis record deleted.', 'info')
    return redirect(url_for('diagnosis.history'))

@diagnosis_bp.route('/diagnosis/edit/<int:id>', methods=['POST'])
@login_required
def edit_diagnosis(id):
    from app.models.diagnosis import Diagnosis
    from extensions import db
    diagnosis = Diagnosis.query.get_or_404(id)
    diagnosis.patient_name = request.form.get('patient_name')
    diagnosis.patient_age = request.form.get('patient_age')
    diagnosis.patient_gender = request.form.get('patient_gender')
    db.session.commit()
    flash('Patient record updated.', 'success')
    return redirect(url_for('diagnosis.history'))

@diagnosis_bp.route('/diagnosis/<int:id>')
def view_diagnosis(id):
    from app.models.diagnosis import Diagnosis
    diagnosis = Diagnosis.query.get_or_404(id)
    
    result = {
        'illness_id': diagnosis.illness_id,
        'illness_name_en': diagnosis.illness.name_en,
        'illness_name_kh': diagnosis.illness.name_kh,
        'score': diagnosis.score,
        'risk_level': diagnosis.risk_level
    }
    
    return render_template('result.html', 
                           result=result, 
                           patient_name=diagnosis.patient_name,
                           patient_age=diagnosis.patient_age,
                           patient_gender=diagnosis.patient_gender)
