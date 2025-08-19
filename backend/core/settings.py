import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.getenv('DJANGO_SECRET_KEY','dev-insecure')
DEBUG = os.getenv('DJANGO_DEBUG','1')=='1'
ALLOWED_HOSTS = [h.strip() for h in os.getenv('DJANGO_ALLOWED_HOSTS','localhost,127.0.0.1').split(',')]

INSTALLED_APPS = [
  'django.contrib.admin','django.contrib.auth','django.contrib.contenttypes','django.contrib.sessions','django.contrib.messages','django.contrib.staticfiles',
  'rest_framework','catalog','orders'
]
MIDDLEWARE = [
  'django.middleware.security.SecurityMiddleware',
  'django.contrib.sessions.middleware.SessionMiddleware',
  'django.middleware.common.CommonMiddleware',
  'django.middleware.csrf.CsrfViewMiddleware',
  'django.contrib.auth.middleware.AuthenticationMiddleware',
  'django.contrib.messages.middleware.MessageMiddleware',
  'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
ROOT_URLCONF = 'core.urls'
TEMPLATES = [{
  'BACKEND':'django.template.backends.django.DjangoTemplates',
  'DIRS':[BASE_DIR/'templates'],
  'APP_DIRS':True,
  'OPTIONS':{'context_processors':['django.template.context_processors.debug','django.template.context_processors.request','django.contrib.auth.context_processors.auth','django.contrib.messages.context_processors.messages']}
}]
WSGI_APPLICATION = 'core.wsgi.application'
ASGI_APPLICATION = 'core.asgi.application'

DATABASES = {'default':{'ENGINE':'django.db.backends.postgresql',
  'NAME':os.getenv('POSTGRES_DB','shoeshop'),
  'USER':os.getenv('POSTGRES_USER','shoeshop'),
  'PASSWORD':os.getenv('POSTGRES_PASSWORD','shoeshop'),
  'HOST':os.getenv('POSTGRES_HOST','db'),
  'PORT':os.getenv('POSTGRES_PORT','5432')}}

LANGUAGE_CODE='uk'
TIME_ZONE=os.getenv('TIME_ZONE','Europe/Berlin')
USE_I18N=True
USE_TZ=True

STATIC_URL='static/'
STATIC_ROOT=BASE_DIR/'staticfiles'
MEDIA_URL='/media/'
MEDIA_ROOT=BASE_DIR/'media'
DEFAULT_AUTO_FIELD='django.db.models.BigAutoField'

REST_FRAMEWORK={'DEFAULT_RENDERER_CLASSES':['rest_framework.renderers.JSONRenderer','rest_framework.renderers.BrowsableAPIRenderer' if os.getenv('DJANGO_DEBUG','1')=='1' else 'rest_framework.renderers.JSONRenderer']}

# Stripe
STRIPE_PUBLIC_KEY=os.getenv('STRIPE_PUBLIC_KEY','')
STRIPE_SECRET_KEY=os.getenv('STRIPE_SECRET_KEY','')
STRIPE_WEBHOOK_SECRET=os.getenv('STRIPE_WEBHOOK_SECRET','')
STRIPE_CURRENCY='eur'
