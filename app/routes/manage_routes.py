from flask import Blueprint, render_template, redirect, url_for, flash, request
from app.models.illness import Illness
from app.models.symptom import Symptom
from app.models.rule import Rule
from extensions import db
from flask_login import login_required
from app.utils.decorators import admin_required

manage_bp = Blueprint('manage', __name__, url_prefix='/manage')

# --- Illness CRUD ---
@manage_bp.route('/illnesses')
@login_required
@admin_required
def list_illnesses():
    illnesses = Illness.query.all()
    return render_template('manage/illnesses.html', illnesses=illnesses)

@manage_bp.route('/illness/add', methods=['POST'])
@login_required
@admin_required
def add_illness():
    name_en = request.form.get('name_en')
    name_kh = request.form.get('name_kh')
    icon_class = request.form.get('icon_class', 'fas fa-notes-medical')
    if name_en and name_kh:
        new_illness = Illness(name_en=name_en, name_kh=name_kh, icon_class=icon_class)
        db.session.add(new_illness)
        db.session.commit()
        flash('Illness added successfully!', 'success')
    return redirect(url_for('manage.list_illnesses'))

@manage_bp.route('/illness/edit/<int:id>', methods=['POST'])
@login_required
@admin_required
def edit_illness(id):
    illness = Illness.query.get_or_404(id)
    illness.name_en = request.form.get('name_en')
    illness.name_kh = request.form.get('name_kh')
    illness.icon_class = request.form.get('icon_class')
    db.session.commit()
    flash('Illness updated successfully!', 'success')
    return redirect(url_for('manage.list_illnesses'))

@manage_bp.route('/illness/delete/<int:id>')
@login_required
@admin_required
def delete_illness(id):
    illness = Illness.query.get_or_404(id)
    db.session.delete(illness)
    db.session.commit()
    flash('Illness deleted.', 'info')
    return redirect(url_for('manage.list_illnesses'))

# --- Symptom CRUD ---
@manage_bp.route('/symptoms')
@login_required
@admin_required
def list_symptoms():
    symptoms = Symptom.query.all()
    return render_template('manage/symptoms.html', symptoms=symptoms)

@manage_bp.route('/symptom/add', methods=['POST'])
@login_required
@admin_required
def add_symptom():
    symptom_en = request.form.get('symptom_en')
    symptom_kh = request.form.get('symptom_kh')
    if symptom_en and symptom_kh:
        new_symptom = Symptom(symptom_en=symptom_en, symptom_kh=symptom_kh)
        db.session.add(new_symptom)
        db.session.commit()
        flash('Symptom added successfully!', 'success')
    return redirect(url_for('manage.list_symptoms'))

@manage_bp.route('/symptom/edit/<int:id>', methods=['POST'])
@login_required
@admin_required
def edit_symptom(id):
    symptom = Symptom.query.get_or_404(id)
    symptom.symptom_en = request.form.get('symptom_en')
    symptom.symptom_kh = request.form.get('symptom_kh')
    db.session.commit()
    flash('Symptom updated successfully!', 'success')
    return redirect(url_for('manage.list_symptoms'))

@manage_bp.route('/symptom/delete/<int:id>')
@login_required
@admin_required
def delete_symptom(id):
    symptom = Symptom.query.get_or_404(id)
    db.session.delete(symptom)
    db.session.commit()
    flash('Symptom deleted.', 'info')
    return redirect(url_for('manage.list_symptoms'))

# --- Rule Management ---
@manage_bp.route('/rules')
@login_required
@admin_required
def list_rules():
    rules = Rule.query.all()
    illnesses = Illness.query.all()
    symptoms = Symptom.query.all()
    return render_template('manage/rules.html', rules=rules, illnesses=illnesses, symptoms=symptoms)

@manage_bp.route('/rule/add', methods=['POST'])
@login_required
@admin_required
def add_rule():
    illness_id = request.form.get('illness_id')
    symptom_id = request.form.get('symptom_id')
    weight = request.form.get('weight')
    
    if illness_id and symptom_id and weight:
        new_rule = Rule(illness_id=illness_id, symptom_id=symptom_id, weight=float(weight))
        db.session.add(new_rule)
        db.session.commit()
        flash('Rule added successfully!', 'success')
    return redirect(url_for('manage.list_rules'))

@manage_bp.route('/rule/edit/<int:id>', methods=['POST'])
@login_required
@admin_required
def edit_rule(id):
    rule = Rule.query.get_or_404(id)
    rule.illness_id = request.form.get('illness_id')
    rule.symptom_id = request.form.get('symptom_id')
    rule.weight = float(request.form.get('weight'))
    db.session.commit()
    flash('Rule updated successfully!', 'success')
    return redirect(url_for('manage.list_rules'))

@manage_bp.route('/rule/delete/<int:id>')
@login_required
@admin_required
def delete_rule(id):
    rule = Rule.query.get_or_404(id)
    db.session.delete(rule)
    db.session.commit()
    flash('Rule deleted.', 'info')
    return redirect(url_for('manage.list_rules'))
