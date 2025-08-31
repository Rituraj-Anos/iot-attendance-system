from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from datetime import timedelta
from app.models import Student
from app import db

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    rfid_tag = data.get('rfid_tag', '').strip()
    if not rfid_tag:
        return jsonify({'msg': 'RFID tag required'}), 400

    student = Student.query.filter_by(rfid_tag=rfid_tag).first()
    if not student:
        return jsonify({'msg': 'Student not found'}), 401

    access_token = create_access_token(
        identity=str(student.id),
        expires_delta=timedelta(hours=24)
    )
    return jsonify({'access_token': access_token}), 200

@auth_bp.route('/verify', methods=['GET'])
@jwt_required()
def verify_token():
    user_id = get_jwt_identity()
    student = Student.query.get(int(user_id))
    if not student:
        return jsonify({'msg': 'Invalid token'}), 401
    return jsonify({'student': student.to_dict()}), 200
