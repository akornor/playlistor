web: uv run --env-file .env --no-sync python manage.py runserver
worker: REMAP_SIGTERM=SIGQUIT uv run --env-file .env --no-sync python manage.py runworker
redis: redis-server
