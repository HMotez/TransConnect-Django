# TransConnect

**A B2B freight marketplace built with Django, made during my first academic project with the framework.**

Shippers publish what they need to move. Carriers answer with an offer: a vehicle, a price and a delivery time. The shipper picks the best one.

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django%20REST%20Framework-3.18-A30000)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![uv](https://img.shields.io/badge/uv-package%20manager-DE5FE9)

> Built for the **Python Framework for the Web** module at **ESPRIT** (class 3IA4, 2026–2027).
> The interface is in French, because the app targets Tunisian companies.

![TransConnect home page](docs/screenshots/01-home.png)

---

## Table of contents

- [What it does](#what-it-does)
- [Screenshots](#screenshots)
- [Business rules](#business-rules)
- [Tech stack and structure](#tech-stack-and-structure)
- [Run it locally](#run-it-locally)
- [How the project grew](#how-the-project-grew)
- [My first academic experience with Django](#my-first-academic-experience-with-django)
- [Author](#author)

---

## What it does

TransConnect has three kinds of users:

| Role | What they can do |
|---|---|
| **Shipper** (*chargeur*) | Create an account and a company, publish expeditions (route, weight, date), edit or delete **only their own** expeditions, follow the offers they receive. |
| **Carrier** (*transporteur*) | Register a fleet of vehicles, browse open expeditions, propose an offer with one of their available vehicles, manage **only their own** vehicles. |
| **Administrator** | Use a customised Django admin with filters, inline editing, a CSV export of offers and an integrity dashboard that detects inconsistent data. |

Visitors who are not logged in can browse the public expedition list. Everything that creates, changes or deletes data requires an account of the right type.

The project also exposes a **REST API** for expeditions at `/api/expeditions/` (Django REST Framework, `ModelViewSet` and `DefaultRouter`).

---

## Screenshots

All screenshots use demo data: fictional Tunisian companies, routes and prices.

### Public pages

| Sign up | Log in |
|---|---|
| ![Sign-up form](docs/screenshots/03-signup.png) | ![Login form](docs/screenshots/02-login.png) |

| Public expedition list (no action buttons for visitors) | Dark mode |
|---|---|
| ![Public expedition list](docs/screenshots/04-expeditions-public.png) | ![Home page in dark mode](docs/screenshots/14-home-dark.png) |

### As a carrier

| Expedition detail with the offers received | Proposing an offer |
|---|---|
| ![Expedition detail seen by a carrier](docs/screenshots/05-expedition-detail-carrier.png) | ![Offer form](docs/screenshots/06-offer-form.png) |

| My vehicles (only my fleet, with edit and delete) | All offers |
|---|---|
| ![Carrier vehicle list](docs/screenshots/07-my-vehicles.png) | ![Offer list](docs/screenshots/08-offers.png) |

### As a shipper

| Edit and delete buttons appear only on my own expeditions | Publishing an expedition (the company is set by the server) |
|---|---|
| ![Expedition list seen by a shipper](docs/screenshots/09-expeditions-shipper.png) | ![New expedition form](docs/screenshots/10-new-expedition.png) |

### Administration and API

| Integrity dashboard (here it flags a vehicle still marked "available" although it is engaged on an accepted offer) | Expedition admin with filters and status badges |
|---|---|
| ![Admin integrity dashboard](docs/screenshots/11-admin-health-check.png) | ![Expedition admin list](docs/screenshots/12-admin-expeditions.png) |

| REST API (`/api/expeditions/`) |
|---|
| ![Browsable REST API](docs/screenshots/13-api-expeditions.png) |

---

## Business rules

The rules live in the models (`clean()`, called by `save()` through `full_clean()`), so they apply everywhere: forms, admin, shell and API.

1. Only a **carrier** company can propose an offer, and only a **shipper** company can publish an expedition.
2. The vehicle used in an offer must **belong to the carrier** making the offer.
3. An expedition accepts new offers only while its status is **published**.
4. A carrier can have only **one active offer** per expedition.
5. **Accepting an offer** marks the expedition as *assigned* and automatically refuses every other pending offer, inside a single database transaction.
6. The vehicle must be **available**.
7. The expedition weight must fit the **maximum capacity of the vehicle type** (light van 1.5 t, van 3.5 t, rigid truck 19 t, semi-trailer 26 t).

Generated identifiers follow strict formats: users `AAuserNN` (for example `26user03`), expeditions `EXP-AA-NNNNN` (for example `EXP-26-00042`).

---

## Tech stack and structure

- **Backend:** Python 3.13, Django 5.2, Django REST Framework, django-filter
- **Database:** SQLite
- **Frontend:** Django templates and hand-written CSS and JavaScript (light and dark theme, animated navigation, a 3D hero scene in pure CSS)
- **Tooling:** [uv](https://docs.astral.sh/uv/) for dependencies, Django `TestCase` for tests

```
myProject/       settings, root URLs, custom admin site, home page view
EntrepriseApp/   custom user model (Utilisateur), companies, sign-up, login, permission mixins
ExpeditionApp/   expeditions: CRUD views, form, REST API (serializer and viewset), tests
VehiculeApp/     carrier fleet: CRUD limited to the owner, tests
offreApp/        offers: creation by the logged-in carrier, business rules, CSV export
templates/       base layout and pages per app (registration/ holds login and sign-up)
static/          CSS (style, home, auth)
docs/            screenshots used in this README
```

---

## Run it locally

You need [uv](https://docs.astral.sh/uv/getting-started/installation/) installed.

```bash
git clone https://github.com/HMotez/TransConnect-Django.git
cd TransConnect-Django
uv sync                                  # creates .venv and installs dependencies
uv run python manage.py migrate          # creates the SQLite database
uv run python manage.py createsuperuser  # an admin account (the email must end with @gmail.com)
uv run python manage.py runserver
```

Then open <http://127.0.0.1:8000/>. Sign up as a shipper or a carrier, create your company, and start publishing expeditions or proposing offers.

Run the tests:

```bash
uv run python manage.py test
```

> The `SECRET_KEY` in `settings.py` is a development key and `DEBUG` is on. This setup is for learning, not for production.

---

## How the project grew

The project was built workshop after workshop. The commit history follows the same path and uses the module's commit convention (`Feat:`, `Fix:`, `Review:`, `AI:`, `Docs:`).

| Workshop | What I built |
|---|---|
| **Models** | Custom user model, companies, vehicles, expeditions and offers from a class diagram. Validators, generated identifiers, and the seven business rules above. |
| **Admin** | A fully customised admin: `list_display`, custom filters (for example "late expeditions"), inlines, a CSV export action, coloured status badges and an integrity dashboard. |
| **Views 1/2** | Function-based views, then refactored into class-based `ListView` and `DetailView`. URLs per app and templates sharing a `base.html`. |
| **Views 2/2** | Full CRUD with `ModelForm`, `CreateView`, `UpdateView` and `DeleteView`. Learning why `fields = '__all__'` is dangerous (mass assignment). |
| **Design** | Light and dark theme, animated navigation, home page with a CSS 3D scene. |
| **Authentication** | Sign-up with `UserCreationForm`, login and logout (logout only by POST), `LoginRequiredMixin`, company creation right after sign-up. |
| **REST API** | Serializer, `ModelViewSet` and `DefaultRouter` for expeditions. |
| **Authorisation** | Carrier-only and shipper-only mixins (`UserPassesTestMixin`), and querysets filtered by owner so that a logged-in user cannot touch another company's data. |

---

## My first academic experience with Django

TransConnect is the first real project I built with Django, and the first time a school project felt like an actual product instead of an exercise.

**Starting from the data.** The first workshop gave us a class diagram and a list of constraints. Turning it into models taught me that the model is the heart of a Django app: if a rule lives in `clean()` and `save()` calls `full_clean()`, it protects the data whether it arrives from a form, the admin or the shell. The first exercise was a "bug hunt" on a broken `Offre` model: a price stored as text, a delay that could be negative, a creation date that changed on every save. Finding these taught me to read a model as carefully as any other code.

**Discovering how much Django gives for free.** The admin surprised me most. With a few lines I had search, filters, inline editing and custom actions. Building the integrity dashboard showed me that the admin is also a place to check the health of the data, not just edit it.

**From functions to classes.** I first wrote views as functions so I understood every step: read the request, query the database, render a template. Rewriting them as class-based views was much shorter, but it only made sense because I knew what the generic views were doing for me. Mixins also made Python's method resolution order concrete: `LoginRequiredMixin` has to sit to the left of the generic view, or the check runs too late.

**Security is a design decision.** The lesson I will remember is the difference between **authentication** and **authorisation**. After adding `LoginRequiredMixin` everywhere, I thought the app was protected. Then, logged in as carrier A, I opened `/vehicules/update/7/` for a vehicle that belonged to carrier B, and I could change it and delete it without any error. Authentication only answers *"who are you?"*. Authorisation answers *"are you allowed to touch this object?"*. The fix was to filter the queryset by the logged-in company, so another company's vehicle simply returns a 404. That 404 also avoids confirming the vehicle even exists. Since then, anything about ownership (which company, which carrier) is decided on the server from `request.user`, never from a value the browser sends, whether it is a form field or an id in the URL.

**Working with AI, transparently.** I used an AI coding assistant during the project, as the module allowed. The rule was to log every use in [`AI_LOG.md`](AI_LOG.md): the prompt, what the AI produced, where it was wrong compared with the specification, and what I corrected. That log turned out to be one of the most useful parts of the project. It forced me to review and understand every suggestion instead of pasting it, and some of the most instructive bugs were in AI-generated code.

**What I take away.** Django rewards understanding its conventions: once I understood the request → URL → view → template path, every new feature fit into the same structure. Next, I want to deploy a Django project for real (environment variables, PostgreSQL, static files in production) and go further with the REST API and testing.

---

## Author

**Moetez Hamzaoui**, student in Artificial Intelligence engineering (3IA4) at ESPRIT, Tunisia.
GitHub: [@HMotez](https://github.com/HMotez)

Thanks to the teaching team of the *Python Framework for the Web* module for the workshops this project is built on.
