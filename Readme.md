# 🚀 CodeCraftHub API

A beginner-friendly **Flask REST API project** to manage courses using CRUD operations.

This project is designed to help you understand:
- How REST APIs work
- How to build APIs using Flask
- How to store data in a JSON file
- How to test APIs using PowerShell / curl

---

# 📌 Project Overview

CodeCraftHub is a simple backend application where users can:

- Create courses
- View all courses
- View a specific course
- Update course details
- Delete courses

All data is stored locally in a file called:
# ✨ Features

- ✅ Full CRUD operations (Create, Read, Update, Delete)
- ✅ JSON file-based storage (no database required)
- ✅ Auto-generated course IDs
- ✅ Input validation
- ✅ Error handling (missing fields, invalid data, not found)
- ✅ Beginner-friendly code with comments

---

# 🛠️ Installation Instructions

## Step 1: Install Python

Download and install Python from:
https://www.python.org/downloads/

Verify installation:

```bash
python --version
Step 2: Create project folder
mkdir codecrafthub
cd codecrafthub
Step 3: Create virtual environment (optional but recommended)
python -m venv venv

Activate it:

Windows (PowerShell)
venv\Scripts\activate
Step 4: Install Flask
pip install flask
Step 5: Add your code

Create a file:

app.py

Paste your Flask API code inside it.

▶️ How to Run the Application

Run the app:

python app.py

You should see:

Running on http://127.0.0.1:5000
Test in browser

Open:

http://127.0.0.1:5000/api/courses
📡 API Endpoints
Base URL
http://127.0.0.1:5000
1. Create Course
Endpoint
POST /api/courses
Example Request (JSON)
{
  "name": "Python Basics",
  "description": "Learn Python from scratch",
  "target_date": "2026-04-10",
  "status": "Not Started"
}
Example Response
{
  "message": "Course added successfully.",
  "course": {
    "id": 1,
    "name": "Python Basics",
    "description": "Learn Python from scratch",
    "target_date": "2026-04-10",
    "status": "Not Started",
    "created_at": "2026-03-18T12:00:00"
  }
}
2. Get All Courses
Endpoint
GET /api/courses
Response
[
  {
    "id": 1,
    "name": "Python Basics",
    "description": "Learn Python from scratch",
    "target_date": "2026-04-10",
    "status": "Not Started",
    "created_at": "2026-03-18T12:00:00"
  }
]
3. Get Course by ID
Endpoint
GET /api/courses/{id}

Example:

GET /api/courses/1
4. Update Course
Endpoint
PUT /api/courses/{id}
Example Request
{
  "name": "Python Basics Updated",
  "description": "Learn Python with projects",
  "target_date": "2026-04-20",
  "status": "In Progress"
}
5. Delete Course
Endpoint
DELETE /api/courses/{id}
🧪 Testing Instructions
Option 1: PowerShell (Recommended for Windows)
Create Course
$body = @{
    name = "Python Basics"
    description = "Learn Python from scratch"
    target_date = "2026-04-10"
    status = "Not Started"
} | ConvertTo-Json

Invoke-RestMethod -Method Post `
    -Uri "http://127.0.0.1:5000/api/courses" `
    -ContentType "application/json" `
    -Body $body
Get All Courses
Invoke-RestMethod -Method Get `
    -Uri "http://127.0.0.1:5000/api/courses"
Update Course
$body = @{
    name = "Updated Course"
    description = "Updated description"
    target_date = "2026-05-01"
    status = "Completed"
} | ConvertTo-Json

Invoke-RestMethod -Method Put `
    -Uri "http://127.0.0.1:5000/api/courses/1" `
    -ContentType "application/json" `
    -Body $body
Delete Course
Invoke-RestMethod -Method Delete `
    -Uri "http://127.0.0.1:5000/api/courses/1"
Option 2: Browser

Open:

http://127.0.0.1:5000/api/courses
⚠️ Error Handling Examples
Missing Field
{
  "error": "Missing required field: description"
}
Invalid Status
{
  "error": "Invalid status value. Allowed values are: Not Started, In Progress, Completed"
}
Invalid Date
{
  "error": "Invalid target_date format. Use YYYY-MM-DD."
}
Course Not Found
{
  "error": "Course not found."
}


Use try/catch:

try {
    Invoke-RestMethod -Method Get -Uri "http://127.0.0.1:5000/api/courses/999"
}
catch {
    $_.Exception.Response.StatusCode.value__
    $_.ErrorDetails.Message
}
🎯 Learning Goals

By completing this project, you will understand:

What REST APIs are

How HTTP methods work (GET, POST, PUT, DELETE)

How to validate data

How backend services handle requests

How to test APIs using PowerShell

🚀 Next Improvements (Optional)

Add a database (SQLite / SQL Server)

Add authentication (JWT)

Build frontend (React / .NET MVC)

Deploy to cloud (AWS / Azure)
