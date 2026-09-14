# syntax=docker/dockerfile:1

FROM python:3.13

# FFmpeg required for the Reddit cog (bot/services/reddit/video_compressor.py)
RUN apt-get update \
    && apt-get install -y --no-install-recommends ffmpeg \
    && rm -rf /var/lib/apt/lists/*

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app
COPY . .

#  Install Iris-bot and dependencies
RUN pip install -e .

RUN chmod +x /app/docker/entrypoint.sh

# The code uses relative paths that are resolved relative to bot/,
# not relative to the project root
WORKDIR /app/bot
CMD ["python", "-m", "bot.main"]
