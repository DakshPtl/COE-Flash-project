# Course Learning Portal

A professional Flask web application with Blueprint architecture for course management.

## Features

- **User Features:**
  - Browse course catalog
  - View detailed course information
  - Responsive design with Bootstrap

- **Admin Features:**
  - Full CRUD operations (Create, Read, Update, Delete)
  - Course management dashboard
  - Form validation and error handling

## Tech Stack

- Flask (Web Framework)
- Flask-SQLAlchemy (Database ORM)
- SQLite (Database)
- Bootstrap 5 (Frontend)
- Jinja2 (Templating)

## Setup Instructions

1. **Install Dependencies:**
   ```
   pip install -r requirements.txt
   ```

2. **Initialize Database:**
   ```
   python setup_db.py
   ```

3. **Run Application:**
   ```
   python run.py
   ```

4. **Access Application:**
   - Homepage: http://127.0.0.1:5000/
   - Courses: http://127.0.0.1:5000/courses/
   - Admin: http://127.0.0.1:5000/admin/

## Project Structure

```
course_learning_portal/
├── app/
│   ├── main/           # Homepage Blueprint
│   ├── courses/        # Course listing & details
│   ├── admin/          # Admin CRUD operations
│   ├── templates/      # Jinja2 templates
│   └── static/         # CSS, JS, images
├── run.py             # Application entry point
└── setup_db.py       # Database initialization
```

## Usage

- **Browse Courses:** Navigate to /courses/ to see all available courses
- **Course Details:** Click any course title to view full details
- **Admin Panel:** Access /admin/ to manage courses (add, edit, delete)
- **Add Course:** Use the admin form to create new courses
- **Edit Course:** Click edit button in admin dashboard
- **Delete Course:** Use delete button with confirmation prompt