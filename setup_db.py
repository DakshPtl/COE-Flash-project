from run import app
from app import db
from app.courses.models import Course

with app.app_context():
    # Create all tables
    db.create_all()
    
    # Add sample courses
    if Course.query.count() == 0:
        c1 = Course(
            title="Python for Beginners",
            description="Learn Python programming from scratch with hands-on examples and projects",
            duration="6 Weeks",
            level="Beginner"
        )
        
        c2 = Course(
            title="Flask Web Development",
            description="Build modern web applications using Flask framework with database integration",
            duration="4 Weeks",
            level="Intermediate"
        )
        
        c3 = Course(
            title="Advanced JavaScript",
            description="Master advanced JavaScript concepts including ES6+, async programming, and frameworks",
            duration="8 Weeks",
            level="Advanced"
        )
        
        db.session.add_all([c1, c2, c3])
        db.session.commit()
        
        print("Database initialized with sample courses!")
    else:
        print("Database already contains courses.")