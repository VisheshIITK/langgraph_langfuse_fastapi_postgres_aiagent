FROM python:3.12-slim

RUN apt-get update 

RUN apt-get install -y vim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/workspace/src:$PYTHONPATH

RUN mkdir -p /workspace
WORKDIR /workspace

RUN pip install 'poetry>=2.3.3'

# Dependencies installation: 
COPY poetry.lock pyproject.toml ./

COPY src/ ./src
COPY configs/ ./configs
COPY scripts/ ./scripts

# Install the project in editable mode
RUN poetry install --no-root

# Make entrypoint script executable - do this before changing user
# RUN chmod +x /workspace/scripts/docker-entrypoint.sh

# Create a non-root user
# RUN useradd -m appuser && chown -R appuser:appuser /app
# USER appuser

EXPOSE 8000

# Command to run the application
# ENTRYPOINT ["/app/scripts/docker-entrypoint.sh"]
CMD ["poetry", "run", "fastapi", "run", "--port", "8000", "--host", "0.0.0.0"]