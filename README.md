# 🥿 ShoeShop Starter (Django + Stripe + Telegram Bot)

A starter backend for an online shoe shop.  
It provides a **Django REST API**, **Stripe checkout integration**, and a base for a **Telegram shop bot**.  
You can connect any frontend (Next.js, Vue, mobile apps, or even plain HTML) via the API.

---

## 🇬🇧 English

### ✨ Features
- Django backend with REST API (`Django REST Framework`)
- Catalog: Products, Variants (sizes, prices), Images
- Orders system
- Stripe Checkout integration (with webhook for payment status)
- Admin panel to manage products and orders
- Ready for integration with a Telegram shop bot

---

### 📦 Installation

#### 1. Clone the repository
```bash
git clone https://github.com/YOUR-USERNAME/shoeshop-backend.git
cd shoeshop-backend/backend
```

#### 2. Create and activate virtual environment
```bash
python -m venv venv
source venv/bin/activate      # Linux / macOS
venv\Scripts\activate         # Windows
```

#### 3. Install dependencies
```bash
pip install -r requirements.txt
```

#### 4. Setup environment variables
Copy `.env.example` to `.env` and configure:
```env
SECRET_KEY=your_django_secret_key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

POSTGRES_DB=shoeshop
POSTGRES_USER=shoeshop
POSTGRES_PASSWORD=shoeshop
POSTGRES_HOST=localhost
POSTGRES_PORT=5432

STRIPE_SECRET_KEY=your_stripe_secret
STRIPE_WEBHOOK_SECRET=your_webhook_secret
```

> ⚠️ Never commit `.env` to GitHub.

#### 5. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

#### 6. Create admin user
```bash
python manage.py createsuperuser
```

#### 7. Start the server
```bash
python manage.py runserver 0.0.0.0:8001
```

Admin panel → [http://127.0.0.1:8001/admin/](http://127.0.0.1:8001/admin/)

---

### 🔌 API Endpoints

- **Products**
  - `GET /api/public/products/` → list products
  - `GET /api/public/products/<id>/` → single product
- **Checkout**
  - `POST /api/public/checkout/` → create Stripe checkout session
  - `POST /api/public/stripe/webhook/` → Stripe webhook (updates order status)

---

### 🤖 Telegram Bot Example

Minimal bot example using `python-telegram-bot` and our API:

```python
from telegram import Update
from telegram.ext import Application, CommandHandler, CallbackContext
import requests

API_URL = "http://127.0.0.1:8001/api/public/products/"

async def start(update: Update, context: CallbackContext):
    await update.message.reply_text("👟 Welcome to ShoeShop Bot! Use /products to browse.")

async def products(update: Update, context: CallbackContext):
    resp = requests.get(API_URL)
    data = resp.json()
    if not data:
        await update.message.reply_text("No products available yet.")
        return

    for p in data:
        msg = f"🥿 {p['name']}\n💰 {p['variants'][0]['price']} USD"
        await update.message.reply_text(msg)

def main():
    app = Application.builder().token("YOUR_TELEGRAM_BOT_TOKEN").build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("products", products))
    app.run_polling()

if __name__ == "__main__":
    main()
```

Run with:
```bash
python bot.py
```

Now users can see products directly in Telegram.

---

### 🚀 Deployment
- Works on **Heroku**, **Render**, **Railway**, or **Docker**.
- Use PostgreSQL in production.
- Configure environment variables on the server.
- For static/media files use Amazon S3 / Backblaze / Cloudflare R2.

---

## 🇺🇦 Українською

### ✨ Можливості
- Бекенд на Django з REST API (`Django REST Framework`)
- Каталог: Товари, Варіанти (розміри, ціни), Фото
- Система замовлень
- Stripe Checkout (з вебхуком для статусів оплати)
- Адмін-панель для керування товарами і замовленнями
- Готовий для інтеграції з Telegram-ботом магазину

---

### 📦 Встановлення

#### 1. Клонувати репозиторій
```bash
git clone https://github.com/YOUR-USERNAME/shoeshop-backend.git
cd shoeshop-backend/backend
```

#### 2. Створити і активувати віртуальне середовище
```bash
python -m venv venv
source venv/bin/activate      # Linux / macOS
venv\Scripts\activate         # Windows
```

#### 3. Встановити залежності
```bash
pip install -r requirements.txt
```

#### 4. Налаштувати змінні оточення
Скопіюй `.env.example` у `.env` і заповни:
```env
SECRET_KEY=тут_твій_django_secret
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

POSTGRES_DB=shoeshop
POSTGRES_USER=shoeshop
POSTGRES_PASSWORD=shoeshop
POSTGRES_HOST=localhost
POSTGRES_PORT=5432

STRIPE_SECRET_KEY=твій_stripe_secret
STRIPE_WEBHOOK_SECRET=твій_webhook_secret
```

> ⚠️ `.env` не завантажувати на GitHub!

#### 5. Зробити міграції
```bash
python manage.py makemigrations
python manage.py migrate
```

#### 6. Створити суперкористувача
```bash
python manage.py createsuperuser
```

#### 7. Запустити сервер
```bash
python manage.py runserver 0.0.0.0:8001
```

Адмінка → [http://127.0.0.1:8001/admin/](http://127.0.0.1:8001/admin/)

---

### 🔌 API Ендпоїнти

- **Товари**
  - `GET /api/public/products/` → список товарів
  - `GET /api/public/products/<id>/` → конкретний товар
- **Оформлення**
  - `POST /api/public/checkout/` → створення Stripe checkout-сесії
  - `POST /api/public/stripe/webhook/` → вебхук Stripe (оновлює статус замовлення)

---

### 🚀 Деплой
- Підходить для **Heroku**, **Render**, **Railway**, або **Docker**.
- У продакшені використовувати PostgreSQL.
- Змінні оточення прописати на сервері.
- Для зображень і статичних файлів використовувати Amazon S3 / Backblaze / Cloudflare R2.

---
