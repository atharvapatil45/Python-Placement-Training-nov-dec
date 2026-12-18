# Cafe Management

A Django app for running a small cafe: menu, categories, orders with a till-receipt view, a dashboard, and a REST API.

## Run it

```bash
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo          # optional: demo menu and orders
python manage.py createsuperuser    # optional: for /admin/
python manage.py runserver
```

Open http://127.0.0.1:8000/

Run the tests with `python manage.py test`.

## Pages

| URL | What it does |
|---|---|
| `/` | Dashboard: open orders, today's sales, best sellers |
| `/orders/` | Orders with search, status filter and pages |
| `/orders/new/` | Take an order (customer, table, up to 6 items) |
| `/orders/<id>/` | Receipt view and status buttons |
| `/menu/` | Menu with search, category and availability filters |
| `/categories/` | Categories with item counts |
| `/admin/` | Django admin |

## REST API (`/api/`)

| Endpoint | Notes |
|---|---|
| `/api/categories/` | CRUD |
| `/api/menu/` | CRUD. Filters: `?search=`, `?category=<id>`, `?available=true` |
| `/api/orders/` | CRUD with nested items. Filters: `?status=PAID`, `?search=<customer>` |

Create an order:

```bash
curl -X POST http://127.0.0.1:8000/api/orders/ -H "Content-Type: application/json" \
  -d '{"customer_name":"Kabir","table_number":5,"items":[{"menu_item":1,"quantity":2}]}'
```

## Rules built in

- Prices are saved on each order line, so changing a menu price never changes old bills.
- A menu item that appears in an order can't be deleted (mark it unavailable instead). A category with items can't be deleted.
- An order needs at least one item, and the same item can't be listed twice.
- Only available items can be ordered.

## Deploy on Vercel

Settings already read `DJANGO_SECRET_KEY` and `DATABASE_URL` from the environment and turn `DEBUG` off on Vercel. Set the Vercel Root Directory to this folder, add a Postgres database, run `migrate` against it from your machine, then redeploy. SQLite can't store data on Vercel.

## Layout

```
Cafe_Management/
  manage.py
  requirements.txt
  cafe_project/        settings, urls
  cafe/
    models.py          Category, MenuItem, Order, OrderItem
    forms.py           forms and the order item formset
    views.py           pages
    serializers.py, api_views.py   REST API
    admin.py, tests.py
    templates/         flat templates
    static/styles.css
    management/commands/seed_demo.py
```
