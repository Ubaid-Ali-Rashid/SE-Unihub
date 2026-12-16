# UniHub (Django website)

## Run it
```
python -m venv venv
venv\Scripts\activate        # Windows   (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
python manage.py makemigrations accounts campus
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/ and the admin at http://127.0.0.1:8000/admin/

## Done so far (about 31%)
- Planning, project setup, 4 apps, base template, CSS theme (light + dark), JS  (8%)
- Models for ALL 17 ERD tables, migrations and admin panel for all of them   (15%)
  - accounts: User, ChecklistItem, UserChecklist
  - campus: Department, Location, Faculty
  - guides: Category, Guideline, Course, Deadline, FAQ
  - community: Society, Event, Announcement, Question, Answer
- Sign up, login (username or email), logout, password reset by email,
  change password, with tests (`python manage.py test`)                       (8%)

## Notes
- Announcement has one extra field not in the ERD: `body` (update the ERD).
- Answers start as not approved; staff approve them in admin (action menu).
- Password reset emails are printed in the terminal (console backend).
  Switch to real SMTP in settings.py before deployment.
- New users are always created with role "student". Staff/admin roles are
  given in the admin panel only.

## Next (weeks 6-7, 17%)
- Department list/detail pages, contacts, campus map with Leaflet
