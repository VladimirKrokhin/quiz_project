FROM python:3.13-slim

WORKDIR /app

RUN apt-get update && apt-get install -y libpq-dev

RUN pip install --no-cache-dir uv

COPY src/quiz_project/pyproject.toml .

RUN uv pip install -e . --system

COPY . .

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]