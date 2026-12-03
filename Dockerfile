FROM python:3.12-slim
WORKDIR /app
COPY server.py .
COPY public public
RUN useradd -m appuser
USER appuser
ENV PORT=8000
EXPOSE 8000
CMD ["python", "server.py"]
