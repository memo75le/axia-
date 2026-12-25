FROM python:3.12-slim
WORKDIR /app
COPY . /app
USER 65532:65532
ENV PLATFORM_MODE=solo PLATFORM_PHASE=1 PLATFORM_ID=19
CMD ["python3", "scripts/run_solo.py"]
