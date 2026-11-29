<div align="center">

# TransConnect

**B2B freight marketplace built with Django**

Shippers publish expeditions · Carriers propose offers · The best offer wins

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/REST%20API-DRF-A30000)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)

![TransConnect](docs/screenshots/01-home.png)

</div>

## About

TransConnect connects companies that need to ship goods with transport companies across Tunisia.

- **Shippers** publish expeditions and receive offers.
- **Carriers** manage their fleet and send offers with a vehicle, a price and a delivery time.
- **Admins** get a customised dashboard with filters, CSV export and data integrity checks.
- **REST API** for expeditions at `/api/expeditions/`.

Each user can only edit their own data. Business rules (vehicle capacity, one active offer per carrier, automatic assignment when an offer is accepted) are enforced in the models.

## My first experience with Django

TransConnect is the first real project I built with Django. What I learned along the way:

- **The model is the heart of the app.** Rules written in `clean()` protect the data whether it comes from a form, the admin or the shell.
- **Django gives a lot for free.** The admin alone gave me search, filters, inline editing and custom actions.
- **Class-based views make sense after writing function views.** Knowing each step made the generic views easy to trust.
- **Authentication is not authorisation.** Being logged in does not mean you may edit another company's vehicle. Filtering querysets by owner fixed it.

Next step: deploying a Django app for real (PostgreSQL, environment variables, static files).

## Screenshots

| Expeditions | Offers on an expedition |
|---|---|
| ![Expeditions](docs/screenshots/09-expeditions-shipper.png) | ![Expedition detail](docs/screenshots/05-expedition-detail-carrier.png) |

| Sign up | Admin integrity dashboard |
|---|---|
| ![Sign up](docs/screenshots/03-signup.png) | ![Admin](docs/screenshots/11-admin-health-check.png) |

## Getting started

Requires Python 3.13 and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/HMotez/TransConnect-Django.git
cd TransConnect-Django
uv sync
uv run python manage.py migrate
uv run python manage.py createsuperuser
uv run python manage.py runserver
```

Open <http://127.0.0.1:8000>, sign up as a shipper or a carrier, and create your company.

Run the tests with `uv run python manage.py test`.

## Author

**Moetez Hamzaoui** · [@HMotez](https://github.com/HMotez)
