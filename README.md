# csb2021-owasp-fails
Learning project containing OWASP 2021 top10 fails on purpose

This app is a django app created with help of django tutorial documentation.

(Created django app with `python manage.py startapp todoapp`)

## Commands
Install dependencies:
`pip install nh3`

DB migrations are made by running:
1. `python manage.py makemigrations`
2. `python manage.py migrate`

To run the dev server:
- `python manage.py runserver`
The server starts on port 8000 by default.
The app starts in http://127.0.0.1:8000/todos/


### random temp db migration commands
`python manage.py makemigrations todoapp`
`python manage.py sqlmigrate todoapp 0001`
`python manage.py migrate`


## Functionality
- User creation
- User authentication
    - Login
    - Logout
- Note listing
- Note creation
- Note edit


Links:
- django tutorial: https://docs.djangoproject.com/en/3.1/intro/tutorial01/
- OWASP top 10:2021: https://top10.owasp.org/2021/
- About Django password hashing: https://docs.djangoproject.com/en/6.1/topics/auth/passwords/#how-django-stores-passwords
- About Django password validation: https://docs.djangoproject.com/en/6.1/topics/auth/passwords/#enabling-password-validation