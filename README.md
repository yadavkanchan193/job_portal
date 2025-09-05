Django Job Portal API Test

1. Overview:-
This is a mini "Job Portal API" built with "Django REST Framework (DRF)" for an interview test.  
It demonstrates API design, business logic, and rate-limiting implementation.

-----

2. Features:-
- Job Post Model
  - Create and list job postings
- Applicant Model
  - Apply to job postings
- Business Logic
  - List jobs sorted by number of applicants
- Rate Limiting
  - Each applicant (by email) can apply to maximum 3 jobs per day

------

3. Techonolgy:-
- Python 3.11.8
- Django 5.0.7
- Django REST Framework
- SQLite (default)

4. Setup:-
- python -m venv env (Create virtual env)
- env\Scripts\activate (Activate virtual environment)
- pip install -r requirements.txt (install)
- python manage.py migrate (run migration file)
- python manage.py runserver (run project)

5. Project Run:-
- Create Job Post
  - Url: http://127.0.0.1:8000/jobs/create_job/
- Apply for a Job
  - Url: http://127.0.0.1:8000/jobs/apply_job/
- List of all jobs
  - Url: http://127.0.0.1:8000/jobs/list_jobdata/
  

