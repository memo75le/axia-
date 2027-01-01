FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd --create-home --uid 10001 axia
COPY backend/app ./app
COPY apps/axia-catalogue ./static/catalogue
COPY apps/axia-account ./apps/axia-account
COPY apps/axia-console ./apps/axia-console
ENV AXIA_CATALOGUE_DIR=/app/static/catalogue
ENV AXIA_ACCOUNT_DIR=/app/apps/axia-account
ENV AXIA_CONSOLE_DIR=/app/apps/axia-console
USER axia
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
