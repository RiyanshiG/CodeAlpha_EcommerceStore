# ShopWave — Simple E-commerce Store (Django version)

This is the **easy version** — everything runs with ONE command, no database
setup, no API keys, no environment variables. Django handles everything.

---

## ✅ Setup — only 5 commands

Open a terminal (Command Prompt / Terminal) inside this folder and run these
one at a time:

```bash
# 1. Install the only 2 packages needed
pip install -r requirements.txt

# 2. Create the database (this creates a file called db.sqlite3 automatically)
python manage.py makemigrations
python manage.py migrate

# 3. Add 8 sample products + create admin account
python manage.py seed

# 4. Start the website
python manage.py runserver
```

Now open your browser → **http://127.0.0.1:8000/**

That's it. No MongoDB, no .env file, no Node.js, nothing else to install.

---

## 🔑 Login details

**Admin account** (created by the seed command):
- Email: `admin@store.com`
- Password: `admin123`

Use this to access the **Admin panel** (link appears in navbar after login)
where you can add/edit/delete products and update order statuses.

You can also create a brand-new customer account using "Register".

---

## 🧭 What you can do

| Page | URL | What it does |
|---|---|---|
| Home | `/` | Browse products, search, filter by category |
| Product detail | click any product | View details, add to cart |
| Cart | `/cart/` | View/update/remove cart items |
| Checkout | `/checkout/` | Enter shipping address, place order |
| My Orders | `/orders/` | See your order history |
| Admin Panel | `/manage/` | (admin only) manage products & orders |
| Register | `/register/` | Create account |
| Login | `/login/` | Sign in |

---

## 📁 Project structure (for your understanding)

```
shopwave/
├── manage.py              ← run this to start the server
├── requirements.txt       ← the 2 packages needed (django, pillow)
├── db.sqlite3              ← created automatically (your database!)
├── shopwave/               ← project settings
│   ├── settings.py
│   └── urls.py
└── store/                  ← the actual app (all your code)
    ├── models.py           ← database tables (Product, Order, etc.)
    ├── views.py             ← page logic (what happens on each page)
    ├── urls.py              ← page routes
    ├── forms.py             ← login/register/checkout forms
    ├── cart.py              ← shopping cart logic
    ├── templates/store/     ← all the HTML pages
    ├── static/css/          ← styling
    └── management/commands/seed.py  ← adds sample data
```

---

## 🎥 What to show in your LinkedIn demo video

1. Home page → show products, search, category filters
2. Click a product → product detail page → add to cart
3. View cart → update quantity → proceed to checkout
4. Register a new account
5. Complete checkout → see order confirmation
6. Go to "My Orders" → see order history
7. Log out → log in as admin (`admin@store.com` / `admin123`)
8. Go to Admin panel → add a new product, edit one, change an order's status

---

## 🚀 Uploading to GitHub

1. Create a repo named `CodeAlpha_EcommerceStore`
2. In your project folder, run:
```bash
git init
git add .
git commit -m "ShopWave e-commerce store"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

**Important:** Add a `.gitignore` file (already included) so `db.sqlite3`,
`__pycache__`, and `media/` uploads don't get pushed unnecessarily — but for
this internship it's actually fine to include `db.sqlite3` since it has your
demo data, so feel free to remove it from `.gitignore` if you want reviewers
to see your seeded data immediately.

---

## ❓ Troubleshooting

**"python: command not found"** → try `python3` instead of `python`, and `pip3` instead of `pip`.

**"No module named django"** → run `pip install -r requirements.txt` again. If using `python3`, use `pip3 install -r requirements.txt`.

**Port already in use** → run `python manage.py runserver 8080` and open `http://127.0.0.1:8080/` instead.

**Images not showing for products you add** → make sure you upload an image file in the admin form, or it'll show a placeholder.

**Made a mistake and want to start fresh?** Delete `db.sqlite3`, then run `python manage.py migrate` and `python manage.py seed` again.
