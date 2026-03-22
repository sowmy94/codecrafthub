# CodeCraftHub API with CORS enabled for /api/* routes
# Requirements: pip install Flask flask-cors
from flask import Flask, jsonify, request, abort, render_template
from flask_cors import CORS
import json
import os
from werkzeug.exceptions import HTTPException

app = Flask(__name__)

# Enable CORS for all /api/* routes
CORS(app, resources={r"/api/*": {"origins": "*"}})

DATA_FILE = os.path.join(os.path.dirname(__file__), 'courses.json')
ALLOWED_STATUS = {'draft', 'published', 'archived'}

def load_courses():
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def save_courses(courses):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(courses, f, indent=4, ensure_ascii=False)

def find_course(courses, course_id):
    for c in courses:
        if c.get('id') == course_id:
            return c
    return None

def validate_course_payload(data, partial=False):
    """
    Validate course payload.
    - On creation (partial=False): require title, instructor, duration, status
    - On update (partial=True): allow partial updates, but validate any provided fields
    - status must be one of ALLOWED_STATUS
    - title and instructor must be non-empty strings if provided
    - duration must be a non-empty string if provided
    """
    if not isinstance(data, dict):
        return False, "Payload must be a JSON object"

    if not partial:
        required = ['title', 'instructor', 'duration', 'status']
        for field in required:
            if field not in data:
                return False, f"Missing required field: {field}"

    if 'title' in data:
        title = data['title']
        if not isinstance(title, str) or not title.strip():
            return False, "Field 'title' must be a non-empty string"

    if 'instructor' in data:
        instructor = data['instructor']
        if not isinstance(instructor, str) or not instructor.strip():
            return False, "Field 'instructor' must be a non-empty string"

    if 'duration' in data:
        duration = data['duration']
        if not isinstance(duration, str) or not duration.strip():
            return False, "Field 'duration' must be a non-empty string"

    if 'status' in data:
        if data['status'] not in ALLOWED_STATUS:
            allowed = ', '.join(sorted(ALLOWED_STATUS))
            return False, f"Field 'status' must be one of: {allowed}"

    return True, ""

def format_response(success, message, data=None):
    payload = {"success": success, "message": message}
    if data is not None:
        payload["data"] = data
    return jsonify(payload)

@app.errorhandler(HTTPException)
def handle_http_exception(e):
    message = e.description if getattr(e, 'description', None) else 'Error'
    return jsonify({"success": False, "message": message}), e.code if getattr(e, 'code', None) else 400

# API endpoints (prefixed with /api)
@app.route('/api/courses', methods=['GET'])
def get_courses():
    courses = load_courses()
    return format_response(True, "Courses retrieved", data=courses)

@app.route('/api/courses/<int:course_id>', methods=['GET'])
def get_course(course_id):
    courses = load_courses()
    course = find_course(courses, course_id)
    if not course:
        abort(404, description="Course not found")
    return format_response(True, "Course retrieved", data=course)

@app.route('/api/courses', methods=['POST'])
def create_course():
    if not request.is_json:
        abort(400, description='Request must be JSON')
    data = request.get_json()
    valid, err = validate_course_payload(data, partial=False)
    if not valid:
        abort(400, description=err)

    courses = load_courses()
    new_id = max([c['id'] for c in courses], default=0) + 1

    new_course = {
        'id': new_id,
        'title': data['title'],
        'instructor': data['instructor'],
        'duration': data['duration'],
        'status': data['status']
    }

    # Optional fields
    for field in ['description', 'level', 'category']:
        if field in data:
            new_course[field] = data[field]

    save_courses(courses + [new_course])
    return format_response(True, "Course created successfully", data=new_course), 201

@app.route('/api/courses/<int:course_id>', methods=['PUT'])
def update_course(course_id):
    if not request.is_json:
        abort(400, description='Request must be JSON')
    data = request.get_json()
    valid, err = validate_course_payload(data, partial=True)
    if not valid:
        abort(400, description=err)

    courses = load_courses()
    course = find_course(courses, course_id)
    if not course:
        abort(404, description="Course not found")

    # Update allowed fields if present
    for field in ['title','description','instructor','duration','level','category','status']:
        if field in data:
            if field in ['title','instructor','duration']:
                value = data[field]
                if not isinstance(value, str) or not value.strip():
                    abort(400, description=f"Field '{field}' must be a non-empty string")
            if field == 'status':
                if data['status'] not in ALLOWED_STATUS:
                    allowed = ', '.join(sorted(ALLOWED_STATUS))
                    abort(400, description=f"Field 'status' must be one of: {allowed}")
            course[field] = data[field]

    save_courses(courses)
    return format_response(True, "Course updated successfully", data=course)

@app.route('/api/courses/<int:course_id>', methods=['DELETE'])
def delete_course(course_id):
    courses = load_courses()
    course = find_course(courses, course_id)
    if not course:
        abort(404, description="Course not found")
    courses = [c for c in courses if c.get('id') != course_id]
    save_courses(courses)
    return format_response(True, "Course deleted successfully", data={"id": course_id})

@app.route('/api/health', methods=['GET'])
def health():
    return format_response(True, "OK", data={"status": "ok"})

@app.route('/')
def dashboard():
    return render_template('dashboard.html')

if __name__ == '__main__':
    app.run(debug=True)