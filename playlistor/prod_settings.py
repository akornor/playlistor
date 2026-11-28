import logging

import sentry_sdk
from requests.exceptions import HTTPError
from sentry_sdk.integrations.celery import CeleryIntegration
from sentry_sdk.integrations.django import DjangoIntegration
from sentry_sdk.integrations.logging import LoggingIntegration
from sentry_sdk.integrations.redis import RedisIntegration
from spotipy.exceptions import SpotifyException

from .base_settings import *


def before_send(event, hint):
    if "exc_info" in hint:
        exc_type, exc_value, tb = hint["exc_info"]

        if isinstance(exc_value, (SpotifyException, HTTPError)):
            response = getattr(exc_value, "response", None)
            if getattr(exc_value, "http_status", None) == 404 or (
                getattr(response, "status_code", None) == 404
            ):
                return None

    return event


SENTRY_OPTIONS = {
    "dsn": get_secret("SENTRY_DSN"),
    "integrations": [
        DjangoIntegration(),
        CeleryIntegration(),
        RedisIntegration(),
        LoggingIntegration(
            level=None,
            event_level=logging.ERROR,
            breadcrumb_level=logging.INFO,
        ),
    ],
    "before_send": before_send,
    "attach_stacktrace": False,
    # Keep SDK 2's privacy behavior rather than adopting SDK 3's broader defaults.
    "data_collection": {
        "user_info": False,
        "http_bodies": [],
        "graphql": {"document": False, "variables": False},
        "gen_ai": {"inputs": False, "outputs": False},
        "mcp": {"inputs": False, "outputs": False},
        "database_query_data": False,
        "queues": False,
        "http_headers": {
            "request": {
                "mode": "denylist",
                "terms": ["forwarded", "-ip", "remote-", "via", "-user"],
            },
        },
        "cookies": {
            "mode": "denylist",
            "terms": ["forwarded", "-ip", "remote-", "via", "-user"],
        },
        "url_query_params": {
            "mode": "denylist",
            "terms": ["forwarded", "-ip", "remote-", "via", "-user"],
        },
    },
}

sentry_sdk.init(**SENTRY_OPTIONS)

STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedStaticFilesStorage",
    },
}

STATIC_ROOT = os.path.join(BASE_DIR, "static")

DEBUG = False

SECURE_SSL_REDIRECT = True

ALLOWED_HOSTS = ["www.playlistor.io", "playlistor.io"]

CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.redis.RedisCache",
        "LOCATION": REDIS_URL,
    }
}
