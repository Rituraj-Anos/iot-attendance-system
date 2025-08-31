from app import create_app, db
from app.models import Student

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        if Student.query.count() == 0:
            s = Student(name='Test Student', rfid_tag='123456')
            db.session.add(s)
            db.session.commit()
            print("Sample student added")
    app.run(debug=True)
