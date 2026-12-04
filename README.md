# csb2021-owasp-fails
Learning project containing OWASP 2021 top10 fails on purpose

This app is a django app created with help of django tutorial documentation.

(Created django app with `python manage.py startapp todoapp`)

## How to run
1. Create virtual env: `python -m venv venv` or `python3 -m venv venv`
2. Activate virtual env: `source venv/bin/activate`
3. Install dependencies: `pip install nh3` and django if not installed `python -m pip install Django`
4. Navigate to todoapp directory: `cd todoapp`
5. Do db migrations: `python manage.py migrate`
6. Run the server: `python manage.py runserver` (The app can be found from http://localhost:8000/todos/)
7. Stop the server: `CTRL-C`
8. Deactivate the virtual environment: `deactivate`

## Commands
### DB migrations are made by running:
1. `python manage.py makemigrations`
2. `python manage.py migrate`

### To run the dev server:
- `python manage.py runserver`
- The server starts on port 8000 by default.
- The app starts in http://localhost:8000/todos/
- The admin console starts in http://localhost:8000/admin/

### To create a superuser
- `python manage.py createsuperuser`

### random temp db migration commands
- `python manage.py makemigrations todoapp`
- `python manage.py sqlmigrate todoapp 0001`

## Functionality
- User creation
- User authentication
    - Login
    - Logout
- Note listing
- Note creation
- Note deletion


## Links:
- django tutorial: https://docs.djangoproject.com/en/3.1/intro/tutorial01/
- OWASP top 10:2021: https://top10.owasp.org/2021/
- About Django password hashing: https://docs.djangoproject.com/en/6.1/topics/auth/passwords/#how-django-stores-passwords
- About Django password validation: https://docs.djangoproject.com/en/6.1/topics/auth/passwords/#enabling-password-validation