# Employee Management REST API

This project is a backend REST API built using *Django* and *Django REST Framework (DRF)* to manage employees in a company.  
It supports full CRUD operations, JWT-based authentication, filtering, pagination, and automated testing.

---

##  Features

- Create, Read, Update, and Delete (CRUD) Employees
- JWT Token-based Authentication
- Secure APIs using IsAuthenticated
- Filtering employees by department and role
- Pagination (10 records per page)
- Proper HTTP status codes and validations
- Automated API testing using APITestCase

---

##  Tech Stack

- Python 3
- Django
- Django REST Framework
- Simple JWT
- SQLite (default database)

---
Installation & Setup (Windows)

### 1️ Clone the Repository
```bash
git clone <your-github-repo-link>
cd employee_management
2️.Create Virtual Environment
bash
Copy code
python -m venv env
env\Scripts\activate
3️.Install Dependencies
bash
Copy code
pip install -r requirements.txt
4️.Apply Migrations
bash
Copy code
python manage.py makemigrations
python manage.py migrate
5️.Create Superuser
bash
Copy code
python manage.py createsuperuser
6️.Run Server
bash
Copy code
python manage.py runserver
Server will run at:

cpp
Copy code
http://127.0.0.1:8000/
Authentication (JWT)
This API uses JWT Authentication.

Obtain Token
http
Copy code
POST /api/token/
Request Body

json
Copy code
{
  "username": "admin",
  "password": "password"
}
Response

json
Copy code
{
  "access": "your_access_token",
  "refresh": "your_refresh_token"
}
Use the access token in headers:

makefile
Copy code
Authorization: Bearer <access_token>
API Endpoints
Method	Endpoint	Description
POST	/api/token/	Get JWT token
GET	/api/employees/	List employees
POST	/api/employees/	Create employee
GET	/api/employees/{id}/	Retrieve employee
PUT	/api/employees/{id}/	Update employee
DELETE	/api/employees/{id}/	Delete employee

Running Tests
bash
Copy code
python manage.py test