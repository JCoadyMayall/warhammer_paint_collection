# About
A web app built in the Django framework and deployed on Railway - https://warhammerpaintcollection-production.up.railway.app/paint_collection/

Features user auth and relational database usage (Postgres). The HTMX library was also used for some functionality.

Postgres database is also hosted on Railway.


Users can register and login. They can the search for miniature paints and add them to their collection, which persists due to being stored in a database.

# Purpose
The main purpose for this project was to make use of Django's built-in user auth features and to practice connecting a database to a project and managing it.

# Additional Features
I would like to add additional functionality to this app as follows:
- A feature that recommends other similar paints based on hex value calculations.
- Access to additional information for each paint when clicked.

# Dependencies
This app has the following dependencies (as in requirements.txt):
```
asgiref==3.13.0
click==8.5.1
Django==6.1.3
django-autocomplete-light==5.0.0
django-click==2.5.0
django-daisy-forms==0.1.0
django-htmx==1.29.0
gunicorn==27.0.1
psycopg2==2.9.13
python-dotenv==1.2.4
semver==3.1.2
sqlparse==0.6.1
tailwindcss==0.0.1
tzdata==2026.6
whitenoise==6.12.0

```
