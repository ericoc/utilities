from pathlib import Path


# Build paths inside the project like this: BASE_DIR / "subdir".
BASE_DIR = Path(__file__).resolve().parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = "Example123!"

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = False

ALLOWED_HOSTS = ("utilities.ericoc.com",)

# Django REST Framework API.
REST_FRAMEWORK = {
    "COERCE_DECIMAL_TO_STRING": False,
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.LimitOffsetPagination",
    "DEFAULT_RENDERER_CLASSES": (
        "rest_framework.renderers.BrowsableAPIRenderer",
        "rest_framework.renderers.JSONRenderer",
    ),
    "PAGE_SIZE": 50,
}

# Application definition.
INSTALLED_APPS = (
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "apps.CoreConfig",
    "apps.ElectricConfig",
    "apps.NaturalGasConfig",
    "apps.WaterConfig"
)

LOGIN_URL = "/login/"
LOGOUT_URL = "/logout/"
LOGIN_REDIRECT_URL = "/add/"
LOGOUT_REDIRECT_URL = "/"

WEBSITE_TITLE = "Utilities Example"

# Logging.
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {
            "format": "{levelname} {asctime} {module} {process:d} {thread:d} {message}",
            "style": "{",
        },
    },
    "handlers": {
        "console": {
            "level": "WARNING",
            "class": "logging.StreamHandler",
            "formatter": "verbose",
        },
        "mail_admins": {
            "level": "WARNING",
            "class": "django.utils.log.AdminEmailHandler",
        },
    },
    "loggers": {
        "django": {
            "handlers": ("console", "mail_admins",),
            "level": "WARNING",
            "propagate": True,
        },
    },
}

# Middleware.
MIDDLEWARE = (
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
)

ROOT_URLCONF = "urls"
SITE_ID = 1

# Templates.
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "apps.core.contexts.contexts",
            ],
        },
    },
]

WSGI_APPLICATION = "wsgi.application"

# Database.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": Path(Path(BASE_DIR), Path("utilities.sqlite3")),
        "SCHEMA": "utilities",
    },
}

# Default primary key field type.
DEFAULT_AUTO_FIELD = "django.db.models.AutoField"

# Utility definitions.
UTILITIES = {
    "electric": {
        "color": "#e4a11b",
        "datatables_fmt": "datetime('DDDD, tt')",
        "icon": "lightbulb",
        "long": "Kilowatt-Hours",
        "page_length": "24",
        "short": "kWh",
        "thresholds": (1, 0.75, 0.5),
        "title": "Electric",
    },
    "natural_gas": {
        "color": "#853cfd",
        "datatables_fmt": "datetime('MMMM y')",
        "icon": "fan",
        "long": "Hundreds of Cubic Feet",
        "page_length": "12",
        "short": "CCF",
        "thresholds": (50, 25, 10),
        "title": "Natural Gas",
    },
    "water": {
        "color": "#2caffe",
        "datatables_fmt": "date('DDDD')",
        "icon": "droplet",
        "long": "Gallons",
        "page_length": "30",
        "short": "gal",
        "thresholds": (100, 75, 50),
        "title": "Water",
    },
}

ELECTRIC_PREFIX = "peco_electric_usage_interval_data" # peco_electric_usage_interval_data_12345679876543210_1_YYYY-MM-DD_to_YYYY-MM-DD.csv
NATURAL_GAS_PREFIX = "UsageData" # UsageDatsMMDDYYYY.xlsx
WATER_FILENAME = "ChartData.csv" # ChartData.csv

USAGE_FILE_SUFFIXES = ("csv", "xlsx")

# Password validation.
AUTH_PASSWORD_VALIDATORS = (
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
)

# Internationalization.
LANGUAGE_CODE = "en-us"
TIME_ZONE = "America/New_York"
USE_TZ = True

# Media files.
MEDIA_URL = "media/"
MEDIA_ROOT = Path(BASE_DIR, MEDIA_URL)

# Static files (CSS, JavaScript, Images)
STATIC_URL = "static/"
STATIC_ROOT = Path(BASE_DIR, STATIC_URL)

# Home Assistant.
HOMEASSISTANT_URL = "http://homeassistant.local:8123"
HOMEASSISTANT_TOKEN = "SECRET123"
HOMEASSISTANT_CA_FILE = None

EMAIL_SUBJECT_PREFIX = f"[{WEBSITE_TITLE}] "
SERVER_EMAIL = 'utilities@example.com'
ADMINS = [(f"{WEBSITE_TITLE} Administrator", SERVER_EMAIL)]
DEFAULT_FROM_EMAIL = SERVER_EMAIL
DEFAULT_TO_EMAIL = (SERVER_EMAIL,)

MAILERS = {
    "default": {
        "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
        "OPTIONS": {
            "host": "mail.example.com",
            "use_tls": False,
            "port": 25,
        }
    }
}
