#!/bin/sh

echo "Running database migrations..."

alembic upgrade head

echo "Starting Process..."

exec "$@"