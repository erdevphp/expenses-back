import os
from pathlib import Path
from datetime import timedelta

import dj_database_url
from dotenv import load_dotenv

# =====================================================
# BASE
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DJANGO_ENV=True
ENV = "development" if DJANGO_ENV else "production"


# charge .env.development ou .env.production
load_dotenv(BASE_DIR / f".env.{ENV}")

# =====================================================
# SECURITY
# =====================================================

DEBUG = os.getenv("DEBUG", "True") == "True"


SECRET_KEY = os.getenv("SECRET_KEY", "django-dev-secret-key")

ALLOWED_HOSTS = ["*"]

# FRONTEND SAFE (IMPORTANT)
FRONTEND_URL = os.getenv("FRONTEND_URL", "").strip()

# =====================================================
# APPS
# =====================================================

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.sites",

    # third party
    "corsheaders",
    "rest_framework",
    "rest_framework.authtoken",
    "rest_framework_simplejwt.token_blacklist",

    "allauth",
    "allauth.account",
    "allauth.socialaccount",

    "dj_rest_auth",
    "dj_rest_auth.registration",

    # apps
    "apps.accounts",
    "apps.expenses",
    "apps.message",
]

SITE_ID = 1

# =====================================================
# MIDDLEWARE
# =====================================================

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",

    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",

    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",

    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",

    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",

    "allauth.account.middleware.AccountMiddleware",
]

ROOT_URLCONF = "poesam.urls"

# =====================================================
# TEMPLATES (FIX ADMIN ERROR E403)
# =====================================================

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "poesam.wsgi.application"

# =====================================================
# DATABASE
# =====================================================

if DEBUG:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": os.getenv("DB_NAME"),
            "USER": os.getenv("DB_USER"),
            "PASSWORD": os.getenv("DB_PASSWORD"),
            "HOST": os.getenv("DB_HOST"),
            "PORT": os.getenv("DB_PORT"),
        }
    }
else:
    DATABASES = {
        "default": dj_database_url.config(
            default=os.getenv("DATABASE_URL"),
            conn_max_age=600,
            ssl_require=True,
        )
    }

# =====================================================
# AUTH PASSWORD
# =====================================================

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# =====================================================
# INTERNATIONAL
# =====================================================

LANGUAGE_CODE = "fr"
TIME_ZONE = "Indian/Antananarivo"
USE_I18N = True
USE_TZ = True

# =====================================================
# STATIC
# =====================================================

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

# =====================================================
# REST FRAMEWORK
# =====================================================

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "dj_rest_auth.jwt_auth.JWTCookieAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",
    ],
}

# =====================================================
# SIMPLE JWT
# =====================================================

SIMPLE_JWT = {
    "AUTH_HEADER_TYPES": ("Bearer",),
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=5),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=1),
    "ROTATE_REFRESH_TOKENS": False,
    "BLACKLIST_AFTER_ROTATION": True,
}

# =====================================================
# DJ REST AUTH (COOKIE JWT)
# =====================================================

COOKIE_SECURE = os.getenv("COOKIE_SECURE", "False") == "True"
COOKIE_SAMESITE = os.getenv("COOKIE_SAMESITE", "Lax")

print(DEBUG, COOKIE_SAMESITE, COOKIE_SECURE)

REST_AUTH = {
    "USE_JWT": True,

    "JWT_AUTH_COOKIE": "access_token",
    "JWT_AUTH_REFRESH_COOKIE": "refresh_token",

    "JWT_AUTH_HTTPONLY": True,

    "JWT_AUTH_SAMESITE": COOKIE_SAMESITE,
    "JWT_AUTH_COOKIE_USE_SECURE": COOKIE_SECURE,
    "JWT_AUTH_SECURE": COOKIE_SECURE,

    "USER_DETAILS_SERIALIZER": "apps.accounts.serializers.CustomUserSerializer",
}

# =====================================================
# ALLAUTH (NEW VERSION FIX)
# =====================================================

ACCOUNT_LOGIN_METHODS = {"username"}

ACCOUNT_SIGNUP_FIELDS = [
    "username*",
    "password1*",
    "password2*",
]

ACCOUNT_EMAIL_VERIFICATION = "none"

# =====================================================
# CORS + CSRF SAFE
# =====================================================

CORS_ALLOW_CREDENTIALS = True

CORS_ALLOWED_ORIGINS = []
CSRF_TRUSTED_ORIGINS = []

if FRONTEND_URL:
    if FRONTEND_URL.startswith("http"):
        CORS_ALLOWED_ORIGINS = [FRONTEND_URL]
        CSRF_TRUSTED_ORIGINS = [FRONTEND_URL]

# =====================================================
# SECURITY PROD
# =====================================================

if not DEBUG:
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True