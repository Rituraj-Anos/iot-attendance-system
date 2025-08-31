from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app.models import Student
from app import db

students_bp = Blueprint('students', __name__)

@students_bp.route('/api/students', methods=['GET'])
@jwt_required()
def get_students():
    students = Student.query.all()
    return jsonify([s.to_dict() for s in students]), 200

@students_bp.route('/api/students', methods=['POST'])
@jwt_required()
def add_student():
    data = request.get_json() or {}
    name = data.get('name', '').strip()
    rfid_tag = data.get('rfid_tag', '').strip()
    if not name or not rfid_tag:
        return jsonify({'msg': 'Name and RFID tag required'}), 400
    if Student.query.filter_by(rfid_tag=rfid_tag).first():
        return jsonify({'msg': 'RFID tag already exists'}), 409

    student = Student(name=name, rfid_tag=rfid_tag)
    db.session.add(student)
    db.session.commit()
    return jsonify(student.to_dict()), 201
