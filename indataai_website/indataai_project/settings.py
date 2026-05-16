from pathlib import Path

# BASE_DIR = the root folder of your project (indataai_website/)
BASE_DIR = Path(__file__).resolve().parent.parent

# Secret key — keep this private in real projects
SECRET_KEY = 'django-insecure-indataai-hubli-2025-secret-key'

# True = shows error details in browser (only for development)
DEBUG = True

# Allows all hosts while developing
ALLOWED_HOSTS = ['*']

# All installed apps — 'core' is our app
INSTALLED_APPS = [
    'django.contrib.admin',       # Admin panel at /admin/
    'django.contrib.auth',        # Login/logout system
    'django.contrib.contenttypes',
    'django.contrib.sessions',    # Sessions (remembers logged in users)
    'django.contrib.messages',    # Flash messages (success/error alerts)
    'django.contrib.staticfiles', # CSS, JS, images
    'core',                       # OUR app
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',  # Protects forms from attacks
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'indataai_project.urls'  # Main URL file

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # Look for HTML files in /templates/
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'indataai_project.wsgi.application'

# SQLite database — a simple file, no extra setup needed
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'  # Indian timezone
USE_I18N = True
USE_TZ = True

# Static files (CSS, JS, images) served from /static/ URL
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'